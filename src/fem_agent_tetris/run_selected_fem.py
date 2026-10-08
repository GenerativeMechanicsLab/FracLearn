"""Run real FEM for selected Tetris-52 variants.

This is the first real-FEM bridge for `tetris_region_recipe_v1`. It keeps the
Tetris-52 comparison protocol explicit: every backend design has exactly 52
phase-2 cells and `phase_fraction_target = 52 / 180`.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from game.backend import build_real_backend_command
from game.config import load_config
from game.summary import dry_run_real_summary, real_summary_from_backend

from .agents import OpenAITetrisAgent, TemplateTetrisAgent
from .fem_bridge import (
    TETRIS52_FEM_PROTOCOL,
    TETRIS52_PHASE_FRACTION,
    load_tetris_round,
    safe_id,
    tetris52_config,
    tetris_variant_to_design,
)
from .run_round import _experiment_root
from .schema import validate_tetris_fem_reflection
from tetris52_paper_v2.contracts import normalize_system_goal
from tetris52_paper_v2.cycle_observation import (
    read_cycle_observation,
    update_cycle_observation_state,
    write_cycle_observation,
)
from tetris52_paper_v2.goals import sort_by_goal


PRUNE_RAW_FILES = {
    "dump.game_nodes_qs_ovito",
    "dump.game_elements_qs_local",
    "ovito_elements_local_safe.dump",
    "dump.game_elem_status_qs",
    "ovito_elem_status_safe.dump",
    "ovito_nodes_compact.dump",
}
PRUNE_RAW_GLOBS = ("accepted_*.restart", "candidate_*.restart", "adaptive_candidate.restart")


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _write_shell_script(path: Path, command: str) -> None:
    _write_text(path, "#!/usr/bin/env bash\nset -euo pipefail\n\n" + command + "\n")
    path.chmod(0o755)


def _load_optional_json(path_text: str | None) -> dict[str, Any] | None:
    if not path_text or path_text == "none":
        return None
    path = Path(path_text).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"context file not found: {path}")
    record = json.loads(path.read_text(encoding="utf-8"))
    return record if isinstance(record, dict) else None


def _parse_indices(text: str) -> list[int]:
    out: list[int] = []
    for token in text.split(","):
        token = token.strip()
        if token:
            out.append(int(token))
    if not out:
        raise SystemExit("--variant-indices must contain at least one index")
    return out


def _selected_indices(round_dir: Path, compiled: dict[str, Any], explicit: str | None) -> list[int]:
    if explicit:
        return _parse_indices(explicit)
    selected_path = round_dir / "selected_variants.json"
    if not selected_path.exists():
        raise SystemExit("--variant-indices is required when selected_variants.json is missing")
    selected = json.loads(selected_path.read_text(encoding="utf-8"))
    ids = selected.get("selected_variant_ids", [])
    by_id = {variant["variant_id"]: int(variant["variant_index"]) for variant in compiled.get("variants", [])}
    indices = [by_id[variant_id] for variant_id in ids if variant_id in by_id]
    if not indices:
        raise SystemExit(f"no selected variant ids matched compiled variants in {selected_path}")
    return indices


def _preflight_backend_environment(config) -> None:
    missing: list[str] = []
    if not config.backend_root.exists():
        missing.append(f"backend root not found: {config.backend_root}")
    if not config.backend_python.exists():
        missing.append(f"backend python not found: {config.backend_python}")
    if not config.backend_lammps.exists():
        missing.append(f"LAMMPS executable not found: {config.backend_lammps}")
    parts = shlex.split(config.backend_mpirun)
    if not parts:
        missing.append("MATERIAL_GAME_MPIRUN/config backend mpirun is empty")
    elif shutil.which(parts[0]) is None:
        missing.append(f"MPI launcher not found in PATH: {parts[0]}")
    if missing:
        raise SystemExit("Tetris selected FEM preflight failed:\n  - " + "\n  - ".join(missing))


def _path_size(path: Path) -> int:
    if not path.exists():
        return 0
    if path.is_file() or path.is_symlink():
        return path.stat().st_size
    total = 0
    for root, _, files in os.walk(path):
        root_path = Path(root)
        for name in files:
            try:
                total += (root_path / name).stat().st_size
            except OSError:
                pass
    return total


def _cleanup_episode(episode_dir: Path, *, apply: bool, keep_ovito_dump: bool) -> dict[str, Any]:
    actions: list[dict[str, Any]] = []
    keep_raw_files = {"dump.game_nodes_qs_ovito"} if keep_ovito_dump else set()
    if not episode_dir.exists():
        return {"episode_dir": str(episode_dir), "applied": apply, "actions": actions, "bytes": 0}
    for name in sorted(PRUNE_RAW_FILES):
        path = episode_dir / name
        if path.exists() and name not in keep_raw_files:
            actions.append({"kind": "remove_file", "path": str(path), "bytes": _path_size(path)})
    for pattern in PRUNE_RAW_GLOBS:
        for path in sorted(episode_dir.glob(pattern)):
            if path.is_file():
                actions.append({"kind": "remove_file", "path": str(path), "bytes": _path_size(path)})
    if apply:
        for action in actions:
            try:
                Path(action["path"]).unlink()
            except FileNotFoundError:
                pass
    return {
        "episode_dir": str(episode_dir),
        "applied": apply,
        "keep_raw_files": sorted(keep_raw_files),
        "actions": actions,
        "bytes": sum(int(action["bytes"]) for action in actions),
    }


def _copy_kept_ovito_if_present(episode_dir: Path, dest_dir: Path) -> str | None:
    source = episode_dir / "dump.game_nodes_qs_ovito"
    if not source.exists():
        return None
    dest = dest_dir / source.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if source.resolve() != dest.resolve():
        shutil.copy2(source, dest)
    return str(dest)


def _run_one(
    *,
    config,
    mode: str,
    design: dict[str, Any],
    design_path: Path,
    episode_id: str,
    command_script_path: Path,
    stdout_path: Path,
    timeout: float | None,
    cleanup: str,
    keep_copy_dir: Path,
    keep_ovito_dump: bool,
) -> dict[str, Any]:
    command = build_real_backend_command(config=config, design_path=design_path, episode_id=episode_id)
    _write_shell_script(command_script_path, command.shell_string())
    if mode == "dry_run_real":
        summary = dry_run_real_summary(
            episode_id=episode_id,
            design=design,
            command=command.shell_string(),
            episode_dir=command.episode_dir,
        )
    else:
        completed = subprocess.run(
            command.command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=timeout,
        )
        _write_text(stdout_path, completed.stdout or "")
        result_path = command.episode_dir / "result.json"
        if completed.returncode != 0 or not result_path.exists():
            summary = {
                "episode_id": episode_id,
                "design_id": design.get("design_id"),
                "mode": "real",
                "valid_design": True,
                "status": "backend_failed",
                "score": None,
                "score_terms": {},
                "metrics": {},
                "backend": {
                    "command": command.shell_string(),
                    "episode_dir": str(command.episode_dir),
                    "returncode": completed.returncode,
                    "stdout_log": str(stdout_path),
                    "output_tail": (completed.stdout or "")[-4000:],
                },
                "errors": ["backend execution failed"],
            }
        else:
            summary = real_summary_from_backend(
                episode_id=episode_id,
                design=design,
                backend_result_path=result_path,
                command=command.shell_string(),
            )
            summary["backend"]["stdout_log"] = str(stdout_path)
            if keep_ovito_dump:
                ovito_copy = _copy_kept_ovito_if_present(command.episode_dir, keep_copy_dir)
                if ovito_copy:
                    summary["backend"]["kept_ovito_nodes_copy"] = ovito_copy
            if cleanup == "keep_essential":
                summary["backend"]["cleanup"] = _cleanup_episode(
                    command.episode_dir,
                    apply=True,
                    keep_ovito_dump=keep_ovito_dump,
                )
    summary["comparison_protocol"] = TETRIS52_FEM_PROTOCOL
    summary["phase2_count"] = 52
    summary["phase_fraction_target"] = TETRIS52_PHASE_FRACTION
    return summary


def _summary_score(summary: dict[str, Any]) -> str:
    value = summary.get("score")
    return "None" if value is None else f"{float(value):.6g}"


def _compact_crack_map(summary: dict[str, Any]) -> dict[str, Any]:
    crack = summary.get("crack_path_design_grid")
    if not isinstance(crack, dict):
        return {}
    out: dict[str, Any] = {}
    for key in ("row_order", "combined_material_crack_ascii", "crack_time_ascii", "summary"):
        if key in crack:
            out[key] = crack[key]
    return out


def _compact_metrics(summary: dict[str, Any]) -> dict[str, Any]:
    metrics = summary.get("metrics")
    if not isinstance(metrics, dict):
        return {}
    preferred = [
        "peak_force_nN",
        "final_force_nN",
        "final_to_peak_force_ratio",
        "largest_snap_nm",
        "damage_area_cells",
        "actual_crack_length",
        "effective_fracture_energy",
    ]
    return {key: metrics[key] for key in preferred if key in metrics}


def _build_tetris_fem_feedback(
    *,
    source_run: str,
    source_round: int,
    recipe: dict[str, Any],
    selected: list[dict[str, Any]],
    summaries: list[dict[str, Any]],
    mode: str,
    keep_ovito_dump: bool,
    system_goal: dict[str, Any],
) -> dict[str, Any]:
    by_design = {summary.get("design_id"): summary for summary in summaries}
    designs: list[dict[str, Any]] = []
    for item in selected:
        summary = by_design.get(item["design_id"], {})
        designs.append(
            {
                "variant_id": item["variant_id"],
                "source_variant_index": item["source_variant_index"],
                "design_id": item["design_id"],
                "status": summary.get("status"),
                "score": summary.get("score"),
                "score_protocol": summary.get("score_protocol"),
                "score_terms": summary.get("score_terms", {}),
                "metrics": _compact_metrics(summary),
                "failure_mode": summary.get("failure_mode"),
                "feedback_text": summary.get("feedback_text", ""),
                "crack_path_design_grid": _compact_crack_map(summary),
                "design_ascii_preview": item.get("design_ascii_preview", []),
                "dof_state": item.get("dof_state", {}),
                "region_allocation": item.get("region_allocation", []),
            }
        )
    numeric = [item for item in designs if isinstance(item.get("score"), (int, float))]
    by_score_desc = sorted(numeric, key=lambda item: float(item["score"]), reverse=True)
    by_score_asc = sorted(numeric, key=lambda item: float(item["score"]))
    goal = normalize_system_goal(system_goal)
    by_objective = sort_by_goal(designs, goal)
    return {
        "evidence_type": "real_fem" if mode == "real" else "dry_run_real",
        "protocol": TETRIS52_FEM_PROTOCOL,
        "source_run": source_run,
        "source_round": source_round,
        "mode": mode,
        "phase2_count": 52,
        "phase_fraction_target": TETRIS52_PHASE_FRACTION,
        "system_goal": goal.to_dict(),
        "objective_guidance": {
            "primary": goal.goal_text,
            "primary_metric": goal.primary_metric,
            "secondary_metrics": list(goal.secondary_metrics),
            "avoid_metrics": list(goal.avoid_metrics),
            "maximize": goal.maximize,
            "do_not_optimize": "Do not exploit edge artifacts or storage/report artifacts unless explicitly studying artifact suppression.",
        },
        "agent_recipe_summary": {
            "family_name": recipe.get("family_name"),
            "mechanistic_hypothesis": recipe.get("mechanistic_hypothesis"),
            "regions": recipe.get("regions", []),
            "design_dofs": recipe.get("design_dofs", []),
        },
        "selected_designs": designs,
        "rankings": {
            "best_by_score": by_score_desc[:3],
            "worst_by_score": by_score_asc[:3],
            "best_by_system_goal": by_objective[:3],
        },
        "summary": {
            "selected_count": len(designs),
            "ok_count": sum(1 for item in designs if item.get("status") == "ok"),
            "failed_count": sum(1 for item in designs if item.get("status") not in {"ok", "dry_run"}),
            "best_score": by_score_desc[0]["score"] if by_score_desc else None,
            "worst_score": by_score_asc[0]["score"] if by_score_asc else None,
            "keep_ovito_dump": keep_ovito_dump,
        },
    }


def _reflection_evidence_context(fem_feedback: dict[str, Any]) -> dict[str, Any]:
    """Build a deterministic evidence-first context for the FEM reflection agent."""
    designs = fem_feedback.get("selected_designs", []) if isinstance(fem_feedback.get("selected_designs"), list) else []
    scored = [item for item in designs if isinstance(item.get("score"), (int, float))]
    system_goal = fem_feedback.get("system_goal", {"goal_id": "full_score"})
    by_objective = sort_by_goal(designs, system_goal)
    best = by_objective[0] if by_objective else max(scored, key=lambda item: float(item["score"]), default={})
    worst = min(scored, key=lambda item: float(item["score"]), default={})

    def _terms(item: dict[str, Any]) -> dict[str, Any]:
        terms = item.get("score_terms") if isinstance(item.get("score_terms"), dict) else {}
        metrics = item.get("metrics") if isinstance(item.get("metrics"), dict) else {}
        return {
            "score": item.get("score"),
            "total_crack_surface": terms.get("total_crack_surface") or terms.get("crack_surface_creation"),
            "work_to_target_extension": terms.get("work_to_target_extension"),
            "energy_balance_effective_75nm": terms.get("energy_balance_effective_75nm"),
            "stable_crack_growth": terms.get("stable_crack_growth"),
            "residual_load_capacity": terms.get("residual_load_capacity"),
            "edge_artifact_score": terms.get("edge_artifact_score"),
            "instability_penalty": terms.get("instability_penalty"),
            "phase2_cluster_count": terms.get("phase2_cluster_count"),
            "largest_snap_nm": metrics.get("largest_snap_nm"),
        }

    evidence_rows: list[dict[str, Any]] = []
    for item in designs:
        row = {
            "variant_id": item.get("variant_id"),
            "design_id": item.get("design_id"),
            "status": item.get("status"),
            "dof_state": item.get("dof_state", {}),
            "metrics": _terms(item),
            "crack_map_summary": (
                item.get("crack_path_design_grid", {}).get("summary", {})
                if isinstance(item.get("crack_path_design_grid"), dict)
                else {}
            ),
        }
        evidence_rows.append(row)

    best_summary = _terms(best) if best else {}
    worst_summary = _terms(worst) if worst else {}
    return {
        "protocol": "tetris52_scientific_reflection_context_v1",
        "system_goal": normalize_system_goal(system_goal).to_dict(),
        "purpose": (
            "Force evidence-before-interpretation. The agent should use these rows to update a "
            "hypothesis ledger and propose preserve/perturb/ablate next-cycle steps."
        ),
        "within_cycle_role_boundary": {
            "reflection_is_record_only": True,
            "optimizer_controls_batch_selection": True,
            "agent_must_not_redesign_until_next_cycle": True,
        },
        "current_batch_summary": {
            "selected_count": len(designs),
            "scored_count": len(scored),
            "best_variant_id": best.get("variant_id"),
            "best_metrics": best_summary,
            "worst_variant_id": worst.get("variant_id"),
            "worst_metrics": worst_summary,
        },
        "evidence_rows": evidence_rows,
        "required_reflection_disciplines": [
            "Fill evidence_table with concrete observed score/crack/design facts before interpretation.",
            "Compare current best to any provided global/campaign champion; do not ignore champion features.",
            "Update the hypothesis ledger with claims, evidence for, evidence against, status, and action.",
            "Use next_design_experiment to separate preserve_features, perturb_features, and ablation_tests for the next cycle, not for immediate within-cycle geometry changes.",
            "Do not silently remove a design feature that was present in the current or global champion.",
        ],
    }


def _make_reflection_agent(agent_name: str, *, model: str):
    if agent_name == "none":
        return None
    if agent_name == "template":
        return TemplateTetrisAgent()
    if agent_name == "openai":
        return OpenAITetrisAgent(model=model, system_prompt="")
    raise SystemExit(f"unknown reflection agent: {agent_name}")


def _report(
    *,
    run_id: str,
    source_run: str,
    source_round: int,
    recipe: dict[str, Any],
    selected: list[dict[str, Any]],
    summaries: list[dict[str, Any]],
    mode: str,
    cleanup: str,
    keep_ovito_dump: bool,
    feedback_path: Path,
    reflection_path: Path | None,
    system_goal: dict[str, Any],
) -> str:
    by_design = {summary.get("design_id"): summary for summary in summaries}
    lines = [
        f"# Tetris-52 Selected FEM Run `{run_id}`",
        "",
        f"- comparison protocol: `{TETRIS52_FEM_PROTOCOL}`",
        f"- source Tetris run: `{source_run}`",
        f"- source round: `{source_round}`",
        f"- mode: `{mode}`",
        f"- cleanup: `{cleanup}`",
        f"- keep OVITO node dump: `{keep_ovito_dump}`",
        f"- FEM feedback file: `{feedback_path}`",
        f"- FEM reflection file: `{reflection_path or ''}`",
        f"- phase-2 cells: `52`",
        f"- phase fraction target: `{TETRIS52_PHASE_FRACTION:.12f}`",
        f"- system goal: `{system_goal.get('goal_id', 'full_score')}`",
        f"- primary metric: `{system_goal.get('primary_metric', 'score')}`",
        "",
        "## Agent Hypothesis",
        "",
        f"> {recipe.get('mechanistic_hypothesis', '')}",
        "",
        "## FEM Summary",
        "",
        "| variant | status | score | backend score protocol | result | stdout |",
        "|---|---|---:|---|---|---|",
    ]
    for item in selected:
        summary = by_design.get(item["design_id"], {})
        backend = summary.get("backend") or {}
        lines.append(
            f"| `{item['variant_id']}` | `{summary.get('status')}` | {_summary_score(summary)} | "
            f"`{summary.get('score_protocol', '')}` | `{backend.get('result_json', '')}` | `{backend.get('stdout_log', '')}` |"
        )
    lines += ["", "## Selected Designs", ""]
    for item in selected:
        lines += [
            f"### {item['variant_id']}",
            "",
            f"- source variant index: `{item['source_variant_index']}`",
            f"- backend design id: `{item['design_id']}`",
            "",
            "```text",
            *item.get("design_ascii_preview", []),
            "```",
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-run", required=True)
    parser.add_argument("--source-round", type=int, default=0)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--round-index", type=int, default=0)
    parser.add_argument("--variant-indices", help="comma-separated source variant indices; defaults to selected_variants.json")
    parser.add_argument("--mode", choices=["dry_run_real", "real"], default="dry_run_real")
    parser.add_argument("--config", type=Path)
    parser.add_argument("--mpi-procs", type=int, default=24)
    parser.add_argument("--max-parallel", type=int, default=1)
    parser.add_argument("--timeout", type=float)
    parser.add_argument("--cleanup", choices=["none", "keep_essential"], default="keep_essential")
    parser.add_argument(
        "--keep-ovito-dump",
        action="store_true",
        help="Keep and copy dump.game_nodes_qs_ovito. Defaults off to save storage.",
    )
    parser.add_argument("--reflection-agent", choices=["none", "template", "openai"], default="template")
    parser.add_argument(
        "--previous-memory",
        default="none",
        help="Optional rolling campaign/global memory so FEM reflection can compare against prior champions.",
    )
    parser.add_argument(
        "--cycle-observation-in",
        default="none",
        help="Optional cumulative within-cycle observation state for reflection only.",
    )
    parser.add_argument(
        "--cycle-observation-out",
        default="",
        help="Optional path to write updated cumulative within-cycle observation state.",
    )
    parser.add_argument("--model", default="gpt-5.4")
    parser.add_argument("--system-goal", default="full_score")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)

    source_round_dir = _experiment_root() / args.source_run / f"round_{args.source_round:03d}"
    recipe, compiled, feedback = load_tetris_round(source_round_dir)
    system_goal = normalize_system_goal(args.system_goal).to_dict()
    previous_memory = _load_optional_json(args.previous_memory)
    previous_cycle_observation = read_cycle_observation(args.cycle_observation_in)
    variants = compiled.get("variants", [])
    indices = _selected_indices(source_round_dir, compiled, args.variant_indices)
    selected_variants = []
    for index in indices:
        if index < 0 or index >= len(variants):
            raise SystemExit(f"variant index out of range: {index}; source has {len(variants)} variants")
        variant = variants[index]
        if not variant.get("valid", False):
            raise SystemExit(f"selected variant is invalid and cannot be sent to FEM: {variant.get('variant_id')}")
        selected_variants.append(variant)

    run_dir = _experiment_root() / args.run_id
    round_dir = run_dir / f"round_{args.round_index:03d}"
    if round_dir.exists() and not args.overwrite:
        raise SystemExit(f"round directory already exists: {round_dir}\nUse --overwrite or a new --run-id.")
    if round_dir.exists() and args.overwrite:
        shutil.rmtree(round_dir)
    round_dir.mkdir(parents=True, exist_ok=True)

    config = tetris52_config(load_config(args.config), mpi_procs=args.mpi_procs)
    _preflight_backend_environment(config)

    run_config = {
        "protocol": TETRIS52_FEM_PROTOCOL,
        "source_run": args.source_run,
        "source_round": args.source_round,
        "source_round_dir": str(source_round_dir),
        "run_id": args.run_id,
        "round_index": args.round_index,
        "variant_indices": indices,
        "mode": args.mode,
        "mpi_procs": args.mpi_procs,
        "max_parallel": args.max_parallel,
        "cleanup": args.cleanup,
        "keep_ovito_dump": bool(args.keep_ovito_dump),
        "reflection_agent": args.reflection_agent,
        "previous_memory": args.previous_memory,
        "cycle_observation_in": args.cycle_observation_in,
        "cycle_observation_out": args.cycle_observation_out,
        "system_goal": system_goal,
        "model": args.model,
        "phase2_count": 52,
        "phase_fraction_target": TETRIS52_PHASE_FRACTION,
        "created_utc": datetime.now(timezone.utc).isoformat(),
    }
    _write_json(run_dir / "run_config.json", run_config)
    _write_json(round_dir / "source_recipe.json", recipe)
    _write_json(round_dir / "source_geometry_feedback.json", feedback)

    selected_records: list[dict[str, Any]] = []
    for local_index, variant in enumerate(selected_variants):
        safe_variant_id = safe_id(str(variant["variant_id"]))
        design_id = f"{safe_variant_id}_tetris52"
        design = tetris_variant_to_design(variant, design_id=design_id)
        design_path = round_dir / "selected_designs" / f"design_{local_index:03d}_{design_id}.json"
        _write_json(design_path, design)
        _write_text(
            round_dir / "selected_designs" / f"design_{local_index:03d}_{design_id}_ascii.txt",
            "\n".join(variant.get("design_ascii_preview", [])) + "\n",
        )
        selected_records.append(
            {
                "local_index": local_index,
                "source_variant_index": int(variant["variant_index"]),
                "variant_id": variant["variant_id"],
                "design_id": design_id,
                "design": design,
                "design_path": str(design_path),
                "design_ascii_preview": variant.get("design_ascii_preview", []),
                "dof_state": variant.get("dof_state", {}),
                "region_allocation": variant.get("region_allocation", []),
            }
        )
    _write_json(round_dir / "selected_variants.json", selected_records)

    summaries: list[tuple[int, dict[str, Any]]] = []
    with ThreadPoolExecutor(max_workers=args.max_parallel) as pool:
        futures = {}
        for item in selected_records:
            local_index = int(item["local_index"])
            design_id = item["design_id"]
            episode_id = f"{safe_id(args.run_id)}_r{args.round_index:03d}_{design_id}"
            future = pool.submit(
                _run_one,
                config=config,
                mode=args.mode,
                design=item["design"],
                design_path=Path(item["design_path"]),
                episode_id=episode_id,
                command_script_path=round_dir / "fem" / f"design_{local_index:03d}_{design_id}_command.sh",
                stdout_path=round_dir / "fem" / f"design_{local_index:03d}_{design_id}_stdout.log",
                timeout=args.timeout,
                cleanup=args.cleanup,
                keep_copy_dir=round_dir / "fem" / f"design_{local_index:03d}_{design_id}_kept_raw",
                keep_ovito_dump=bool(args.keep_ovito_dump),
            )
            futures[future] = local_index
        for future in as_completed(futures):
            summaries.append((futures[future], future.result()))
    ordered = [summary for _, summary in sorted(summaries, key=lambda row: row[0])]
    _write_json(round_dir / "fem" / "summaries.json", ordered)
    for index, summary in enumerate(ordered):
        _write_json(round_dir / "fem" / f"design_{index:03d}_summary.json", summary)
    fem_feedback = _build_tetris_fem_feedback(
        source_run=args.source_run,
        source_round=args.source_round,
        recipe=recipe,
        selected=selected_records,
        summaries=ordered,
        mode=args.mode,
        keep_ovito_dump=bool(args.keep_ovito_dump),
        system_goal=system_goal,
    )
    feedback_path = round_dir / "tetris_fem_feedback.json"
    _write_json(feedback_path, fem_feedback)
    batch_id = args.run_id.rsplit("_", 1)[-1] if "_fem_b" in args.run_id else f"round_{args.round_index:03d}"
    cycle_observation = update_cycle_observation_state(
        previous_state=previous_cycle_observation,
        fem_feedback=fem_feedback,
        batch_id=batch_id,
        feedback_path=str(feedback_path),
    )
    cycle_observation_path = round_dir / "cycle_observation_state.json"
    write_cycle_observation(cycle_observation_path, cycle_observation)
    if args.cycle_observation_out:
        write_cycle_observation(args.cycle_observation_out, cycle_observation)
    reflection_path: Path | None = None
    reflection_agent = _make_reflection_agent(args.reflection_agent, model=args.model)
    if reflection_agent is not None:
        reflection_payload = {
            "protocol": TETRIS52_FEM_PROTOCOL,
            "feedback_type": fem_feedback["evidence_type"],
            "tetris_fem_feedback": fem_feedback,
            "scientific_reflection_context": _reflection_evidence_context(fem_feedback),
            "system_goal": system_goal,
            "previous_learning_memory": previous_memory,
            "within_cycle_observation_state": cycle_observation,
            "reflection_role_boundary": {
                "current_reflection_purpose": "record cumulative evidence for memory and next-cycle redesign",
                "may_change_current_cycle_geometry": False,
                "may_select_current_cycle_batches": False,
                "optimizer_selects_batches_inside_fixed_subspace": True,
            },
        }
        fem_reflection = reflection_agent.reflect_fem(payload=reflection_payload)
        reflection_errors = validate_tetris_fem_reflection(fem_reflection)
        reflection_path = round_dir / "agent_fem_reflection" / "reflection_output.json"
        _write_json(
            reflection_path,
            {
                "reflection": fem_reflection,
                "validation_errors": reflection_errors,
                "payload": reflection_payload,
            },
        )
        if reflection_errors:
            raise SystemExit("Tetris FEM reflection validation failed:\n  - " + "\n  - ".join(reflection_errors))
    _write_text(
        round_dir / "report.md",
        _report(
            run_id=args.run_id,
            source_run=args.source_run,
            source_round=args.source_round,
            recipe=recipe,
            selected=selected_records,
            summaries=ordered,
            mode=args.mode,
            cleanup=args.cleanup,
            keep_ovito_dump=bool(args.keep_ovito_dump),
            feedback_path=feedback_path,
            reflection_path=reflection_path,
            system_goal=system_goal,
        ),
    )
    print(f"wrote Tetris-52 selected FEM run: {round_dir}")
    for summary in ordered:
        print(f"{summary.get('design_id')}: {summary.get('status')} score={summary.get('score')}")
    print(f"report: {round_dir / 'report.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
