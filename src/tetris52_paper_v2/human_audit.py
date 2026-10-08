"""Non-blocking human audit helpers for Tetris-52 paper v2."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from os import PathLike
from pathlib import Path
from typing import Any

from .contracts import ARTIFACT_HUMAN_AUDIT, PROTOCOL_PREFIX, artifact_header, normalize_system_goal


def human_audit_metadata(*, system_goal: str | dict[str, Any]) -> dict[str, Any]:
    return {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_human_audit_v1",
            artifact_role=ARTIFACT_HUMAN_AUDIT,
            audience="human",
            can_feed_agent=False,
        ),
        "system_goal": normalize_system_goal(system_goal).to_dict(),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def render_process_trace(*, run_state: dict[str, Any], campaign_summaries: list[dict[str, Any]]) -> str:
    lines = [
        "# Tetris-52 Paper v2 Process Trace",
        "",
        f"- run id: `{run_state.get('run_id')}`",
        f"- knowledge condition: `{run_state.get('knowledge_condition')}`",
        f"- system goal: `{run_state.get('system_goal', {}).get('goal_id')}`",
        f"- artifact role: `human_audit`",
        f"- can feed agent: `false`",
        "",
        "## Campaign/Cycle Summary",
        "",
        "| campaign | cycle | evaluated | objective best | full-score best | best design | contract | stop reason |",
        "|---|---|---:|---:|---:|---|---|---|",
    ]
    for summary in campaign_summaries:
        contract = summary.get("learning_contract_status", {}) if isinstance(summary.get("learning_contract_status"), dict) else {}
        lines.append(
            f"| `{summary.get('campaign_id')}` | `{summary.get('cycle_id')}` | "
            f"{summary.get('evaluated_variant_count')} | "
            f"{summary.get('objective_summary', {}).get('best')} | "
            f"{summary.get('full_score_summary', {}).get('best')} | "
            f"`{summary.get('best_design_id')}` | `{contract.get('verdict')}` | `{summary.get('stop_reason')}` |"
        )
    lines += [
        "",
        "## Failure-Focused Learning Checks",
        "",
        "| campaign | cycle | champion replay/preserve | silent removal warnings | important removed features |",
        "|---|---|---|---|---|",
    ]
    for summary in campaign_summaries:
        contract = summary.get("learning_contract_status", {}) if isinstance(summary.get("learning_contract_status"), dict) else {}
        lines.append(
            f"| `{summary.get('campaign_id')}` | `{summary.get('cycle_id')}` | "
            f"`{summary.get('champion_preserved_or_replayed')}` | "
            f"`{len(contract.get('silent_ablation_warnings', []))}` | "
            f"`{', '.join(str(item) for item in contract.get('important_removed_features', []))}` |"
        )
    lines += [
        "",
        "## Audit Questions",
        "",
        "- Did the agent use concrete FEM evidence before interpretation?",
        "- Did the harness faithfully compile the declared subspace?",
        "- Did later batches or cycles improve over earlier ones?",
        "- Did the agent preserve, perturb, or ablate champion features explicitly?",
        "- Did the mechanism explanation match the actual geometry and crack-history plots?",
        "- Was improvement within-campaign, across-campaign, both, or neither?",
        "",
    ]
    return "\n".join(lines)


def write_process_trace(path: Path, *, run_state: dict[str, Any], campaign_summaries: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_process_trace(run_state=run_state, campaign_summaries=campaign_summaries), encoding="utf-8")


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_json_if_exists(path: Path) -> dict[str, Any] | None:
    return _read_json(path) if path.exists() else None


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _rel(path: str | Path | None, *, base: Path) -> str:
    if not path:
        return ""
    p = Path(path)
    try:
        return os.path.relpath(p.resolve(), base.resolve())
    except OSError:
        try:
            return os.path.relpath(p, base)
        except ValueError:
            return p.as_posix()


def _md_link(label: str, path: str | Path | None, *, base: Path) -> str:
    if not path:
        return ""
    rel = _rel(path, base=base)
    return f"[{label}]({rel})"


def _md_image(label: str, path: str | Path | None, *, base: Path, width: int = 640) -> str:
    if not path:
        return ""
    rel = _rel(path, base=base).replace('"', "%22")
    return f'<img src="{rel}" alt="{label}" width="{width}">'


def _metric_value(design: dict[str, Any], metric: str) -> Any:
    if metric == "score":
        return design.get("score")
    score_terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
    metrics = design.get("metrics", {}) if isinstance(design.get("metrics"), dict) else {}
    return score_terms.get(metric, metrics.get(metric))


def _variant_from_design_id(design_id: str) -> str:
    return design_id[:-9] if design_id.endswith("_tetris52") else design_id


def _find_design_figure(round_dir: Path, design_id: str, variant_id: str | None) -> Path | None:
    figures = round_dir / "figures"
    candidates = []
    if variant_id:
        candidates.append(figures / f"{variant_id}.png")
    if design_id:
        candidates.append(figures / f"{_variant_from_design_id(design_id)}.png")
        candidates.append(figures / f"{design_id}.png")
    for path in candidates:
        if path.exists():
            return path
    return None


def _find_episode_dir(run_root: Path, *, fem_run_id: str, design_id: str) -> Path | None:
    episodes = run_root / "fem_backend_episodes"
    candidates = [
        episodes / f"{fem_run_id}_r000_{design_id}",
        episodes / f"{fem_run_id}_r000_{_variant_from_design_id(design_id)}",
    ]
    for path in candidates:
        if path.exists():
            return path
    matches = sorted(episodes.glob(f"{fem_run_id}_r000_*{_variant_from_design_id(design_id)}*"))
    return matches[0] if matches else None


def _postprocess_links(episode_dir: Path | None) -> dict[str, str]:
    if episode_dir is None:
        return {}
    post = episode_dir / "postprocess"
    wanted = {
        "crack_path_map": post / "expert_crack_path_map.svg",
        "crack_growth_surface": post / "expert_crack_growth_surface.svg",
        "crack_advance_increment": post / "expert_crack_advance_increment.svg",
        "crack_advance": post / "crack_advance.svg",
        "stress_yy": post / "expert_stress_yy.svg",
        "reaction_force": post / "expert_reaction_force.svg",
        "external_work": post / "expert_external_work.svg",
        "potential_energy": post / "expert_potential_energy.svg",
        "energy_release_proxy": post / "expert_energy_release_proxy.svg",
        "damage_jump": post / "expert_damage_jump.svg",
        "broken_count": post / "expert_broken_count.svg",
        "event_counts": post / "expert_event_counts.svg",
        "game_history": post / "game_history_clean.csv",
        "event_log": post / "event_log.csv",
        "crack_path_csv": post / "crack_path.csv",
        "ascii_grid": post / "crack_path_design_grid_ascii.txt",
        "postprocess_note": post / "EXPERT_POSTPROCESS.md",
    }
    return {key: value.as_posix() for key, value in wanted.items() if value.exists()}


def _load_feedback_designs(run_root: Path, source_run: str, cycle_id: str) -> list[dict[str, Any]]:
    designs: list[dict[str, Any]] = []
    pattern = f"{source_run}_fem_b*/round_000/tetris_fem_feedback.json"
    for feedback_path in sorted((run_root / "backend_runs").glob(pattern)):
        feedback = _read_json(feedback_path)
        fem_run_id = feedback_path.parents[1].name
        for index, design in enumerate(feedback.get("selected_designs", [])):
            if not isinstance(design, dict):
                continue
            design_id = str(design.get("design_id") or design.get("variant_id") or "")
            if not design_id:
                continue
            variant_id = str(design.get("variant_id") or _variant_from_design_id(design_id))
            source_round_dir = run_root / "backend_runs" / source_run / "round_000"
            episode_dir = _find_episode_dir(run_root, fem_run_id=fem_run_id, design_id=design_id)
            designs.append(
                {
                    "cycle_id": cycle_id,
                    "fem_run_id": fem_run_id,
                    "feedback_path": feedback_path.as_posix(),
                    "feedback_index": index,
                    "design_id": design_id,
                    "variant_id": variant_id,
                    "status": design.get("status"),
                    "failure_mode": design.get("failure_mode"),
                    "score": design.get("score"),
                    "score_terms": design.get("score_terms", {}),
                    "metrics": design.get("metrics", {}),
                    "source_variant_index": design.get("source_variant_index"),
                    "design_figure": (
                        fig.as_posix()
                        if (fig := _find_design_figure(source_round_dir, design_id=design_id, variant_id=variant_id))
                        else ""
                    ),
                    "episode_dir": episode_dir.as_posix() if episode_dir else "",
                    "postprocess": _postprocess_links(episode_dir),
                    "design_ascii_preview": design.get("design_ascii_preview", []),
                    "crack_path_summary": (
                        design.get("crack_path_design_grid", {}).get("summary")
                        if isinstance(design.get("crack_path_design_grid"), dict)
                        else {}
                    ),
                }
            )
    return designs


def _short_text(text: Any, *, limit: int = 700) -> str:
    clean = " ".join(str(text or "").split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3] + "..."


def _compact_reflection(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    payload = _read_json(path)
    reflection = payload.get("reflection", payload)
    if not isinstance(reflection, dict):
        return None
    return {
        "path": path.as_posix(),
        "hypothesis_status": reflection.get("hypothesis_status"),
        "summary": reflection.get("reflection_summary"),
        "evidence_used": reflection.get("evidence_used", [])[:8],
        "geometry_supported": reflection.get("what_geometry_supported", [])[:5],
        "geometry_failed": reflection.get("what_geometry_failed", [])[:5],
        "champion_comparison": reflection.get("champion_comparison", [])[:5],
        "evidence_table": reflection.get("evidence_table", [])[:6],
        "next_round_updates": reflection.get("next_round_updates", [])[:5],
        "avoid_next_round": reflection.get("avoid_next_round", [])[:5],
        "hypothesis_ledger_updates": reflection.get("hypothesis_ledger_updates", [])[:5],
    }


def _load_cycle_reflections(run_root: Path, source_run: str) -> dict[str, Any]:
    backend = run_root / "backend_runs"
    source_round = backend / source_run / "round_000"
    proposal = _compact_reflection(source_round / "agent_reflection" / "reflection_output.json")
    fem_reflections = []
    pattern = f"{source_run}_fem_b*/round_000/agent_fem_reflection/reflection_output.json"
    for path in sorted(backend.glob(pattern)):
        fem_reflections.append(
            {
                "batch_id": path.parents[2].name.removeprefix(f"{source_run}_fem_"),
                **(_compact_reflection(path) or {"path": path.as_posix()}),
            }
        )
    return {"proposal_reflection": proposal, "fem_reflections": fem_reflections}


def _select_representatives(
    designs: list[dict[str, Any]],
    *,
    primary_metric: str,
    maximize: bool,
    max_representatives: int,
    cycle_best_ids: set[str],
) -> list[dict[str, Any]]:
    if not designs:
        return []

    def key(design: dict[str, Any]) -> tuple[bool, float]:
        value = _metric_value(design, primary_metric)
        if isinstance(value, (int, float)):
            numeric = float(value)
        else:
            numeric = float("-inf") if maximize else float("inf")
        return (design.get("status") == "ok", numeric if maximize else -numeric)

    ordered = sorted(designs, key=key, reverse=True)
    reps: list[dict[str, Any]] = []
    seen: set[str] = set()
    for design in ordered:
        if design.get("design_id") in cycle_best_ids:
            reps.append({**design, "representative_reason": "cycle_best"})
            seen.add(str(design.get("design_id")))
    for design in ordered:
        design_id = str(design.get("design_id"))
        if design_id in seen:
            continue
        reps.append({**design, "representative_reason": "high_objective"})
        seen.add(design_id)
        if len(reps) >= max_representatives:
            break
    return reps[:max_representatives]


def _recipe_summary(recipe: dict[str, Any] | None) -> dict[str, Any]:
    if not recipe:
        return {}
    regions = []
    for region in recipe.get("regions", []):
        if not isinstance(region, dict):
            continue
        regions.append(
            {
                "name": region.get("name"),
                "pattern": region.get("pattern"),
                "block_budget": region.get("block_budget"),
                "x_range": region.get("x_range"),
                "y_range": region.get("y_range"),
                "purpose": region.get("purpose"),
            }
        )
    return {
        "family_name": recipe.get("family_name"),
        "mechanistic_hypothesis": recipe.get("mechanistic_hypothesis") or recipe.get("hypothesis"),
        "design_dofs": recipe.get("design_dofs", []),
        "regions": regions,
    }


def collect_campaign_audit(
    *,
    run_root: str | PathLike[str] | Path,
    campaign_id: str,
    max_representatives: int = 6,
) -> dict[str, Any]:
    """Collect a human-only audit payload for one mechanism campaign.

    The collector intentionally reads machine state and FEM evidence but does
    not write any agent-facing memory. The returned object is marked
    ``can_feed_agent=false``.
    """
    root = Path(run_root)
    campaign_root = root / "campaigns" / campaign_id
    run_state = _read_json_if_exists(root / "run_state.json") or {}
    campaign_state = _read_json_if_exists(campaign_root / "campaign_state.json") or {}
    campaign_memory = _read_json_if_exists(campaign_root / "campaign_memory.json") or {}
    system_goal = (
        campaign_state.get("system_goal")
        or run_state.get("system_goal")
        or campaign_memory.get("system_goal")
        or "full_score"
    )
    goal = normalize_system_goal(system_goal).to_dict()

    cycles: list[dict[str, Any]] = []
    all_designs: list[dict[str, Any]] = []
    for summary_path in sorted((campaign_root / "cycles").glob("s*/cycle_summary.json")):
        summary = _read_json(summary_path)
        cycle_id = str(summary.get("cycle_id") or summary_path.parent.name)
        source_run = f"{root.name}_{campaign_id}_{cycle_id}"
        round_dir = root / "backend_runs" / source_run / "round_000"
        recipe = _recipe_summary(_read_json_if_exists(round_dir / "agent_region_output.json"))
        geometry_gate = _read_json_if_exists(campaign_root / "cycles" / cycle_id / "geometry_gate.json") or {}
        feedback_designs = _load_feedback_designs(root, source_run, cycle_id)
        reflections = _load_cycle_reflections(root, source_run)
        all_designs.extend(feedback_designs)
        cycles.append(
            {
                "cycle_id": cycle_id,
                "summary_path": summary_path.as_posix(),
                "source_run": source_run,
                "round_dir": round_dir.as_posix(),
                "report_path": (round_dir / "report.md").as_posix() if (round_dir / "report.md").exists() else "",
                "recipe": recipe,
                "geometry_gate": geometry_gate,
                "reflections": reflections,
                "summary": summary,
                "evaluated_designs": len(feedback_designs),
            }
        )

    best_ids = {str(cycle["summary"].get("best_design_id")) for cycle in cycles if cycle["summary"].get("best_design_id")}
    representatives = _select_representatives(
        all_designs,
        primary_metric=goal["primary_metric"],
        maximize=bool(goal.get("maximize", True)),
        max_representatives=max_representatives,
        cycle_best_ids=best_ids,
    )
    audit = {
        **human_audit_metadata(system_goal=goal),
        "audit_kind": "campaign_human_audit",
        "run_root": root.as_posix(),
        "run_id": run_state.get("run_id") or root.name,
        "knowledge_condition": run_state.get("knowledge_condition"),
        "campaign_id": campaign_id,
        "campaign_state_path": (campaign_root / "campaign_state.json").as_posix(),
        "campaign_memory_path": (campaign_root / "campaign_memory.json").as_posix(),
        "campaign_state": campaign_state,
        "cycles": cycles,
        "representative_designs": representatives,
        "raw_evidence_counts": {
            "cycles": len(cycles),
            "evaluated_designs": len(all_designs),
            "representative_designs": len(representatives),
        },
    }
    return audit


def _fmt(value: Any, digits: int = 4) -> str:
    if value is None:
        return ""
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def _ascii_block(lines: Any) -> str:
    if not isinstance(lines, list) or not lines:
        return ""
    clean = [str(line) for line in lines[:12]]
    return "```text\n" + "\n".join(clean) + "\n```"


def _bullet_lines(items: Any, *, limit: int = 5) -> list[str]:
    if not isinstance(items, list):
        return []
    return [f"- {_short_text(item, limit=420)}" for item in items[:limit]]


def render_campaign_audit(audit: dict[str, Any], *, output_path: str | Path | None = None) -> str:
    base = Path(output_path).parent if output_path else Path(audit.get("run_root", "."))
    goal = audit.get("system_goal", {})
    campaign_state = audit.get("campaign_state", {}) if isinstance(audit.get("campaign_state"), dict) else {}
    cycles = audit.get("cycles", [])
    representatives = audit.get("representative_designs", [])

    best_cycle = None
    for cycle in cycles:
        if best_cycle is None:
            best_cycle = cycle
            continue
        if (cycle.get("summary", {}).get("objective_summary", {}).get("best") or float("-inf")) > (
            best_cycle.get("summary", {}).get("objective_summary", {}).get("best") or float("-inf")
        ):
            best_cycle = cycle

    lines = [
        f"# Tetris-52 Campaign Human Audit: {audit.get('campaign_id')}",
        "",
        "This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.",
        "",
        f"- artifact role: `{audit.get('artifact_role')}`",
        f"- audience: `{audit.get('audience')}`",
        f"- can feed agent: `{str(audit.get('can_feed_agent')).lower()}`",
        f"- run id: `{audit.get('run_id')}`",
        f"- knowledge condition: `{audit.get('knowledge_condition')}`",
        f"- system goal: `{goal.get('goal_id')}` / primary metric `{goal.get('primary_metric')}`",
        f"- campaign id: `{audit.get('campaign_id')}`",
        "",
        "## Executive Readout",
        "",
    ]
    if best_cycle:
        best_summary = best_cycle.get("summary", {})
        lines += [
            f"- Best observed cycle: `{best_summary.get('cycle_id')}`",
            f"- Best design: `{best_summary.get('best_design_id')}`",
            f"- Best objective: `{_fmt(best_summary.get('objective_summary', {}).get('best'))}`",
            f"- Campaign status: `{campaign_state.get('within_campaign_improvement_status') or campaign_state.get('support_status') or ''}`",
            f"- Evaluated designs: `{audit.get('raw_evidence_counts', {}).get('evaluated_designs')}`",
            "",
        ]

    lines += [
        "## Cycle Trajectory",
        "",
        "| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |",
        "|---|---:|---:|---:|---:|---:|---:|---|---|---|---|",
    ]
    for cycle in cycles:
        summary = cycle.get("summary", {})
        objective = summary.get("objective_summary", {})
        full = summary.get("full_score_summary", {})
        contract = summary.get("learning_contract_status", {}) if isinstance(summary.get("learning_contract_status"), dict) else {}
        valid = f"{summary.get('valid_compiled_variant_count')}/{summary.get('compiled_variant_count')}"
        lines.append(
            f"| `{summary.get('cycle_id')}` | {valid} | {summary.get('evaluated_variant_count')} | "
            f"{_fmt(objective.get('best'))} | {_fmt(objective.get('mean'))} | {_fmt(objective.get('worst'))} | "
            f"{_fmt(full.get('best'))} | `{summary.get('best_design_id')}` | `{contract.get('verdict')}` | "
            f"`{summary.get('champion_preserved_or_replayed')}` | `{summary.get('stop_reason')}` |"
        )

    lines += [
        "",
        "## Agent Mechanism And Geometry",
        "",
        "| cycle | family | mechanism hypothesis | regions | DOFs | backend report |",
        "|---|---|---|---|---|---|",
    ]
    for cycle in cycles:
        recipe = cycle.get("recipe", {})
        regions = []
        for region in recipe.get("regions", []):
            regions.append(
                f"{region.get('name')}:{region.get('pattern')} budget={region.get('block_budget')} "
                f"x={region.get('x_range')} y={region.get('y_range')}"
            )
        dofs = []
        for dof in recipe.get("design_dofs", []):
            if isinstance(dof, dict):
                dofs.append(f"{dof.get('name')}={dof.get('values')}")
        hypothesis = str(recipe.get("mechanistic_hypothesis") or "").replace("\n", " ")
        if len(hypothesis) > 260:
            hypothesis = hypothesis[:257] + "..."
        lines.append(
            f"| `{cycle.get('cycle_id')}` | `{recipe.get('family_name')}` | {hypothesis} | "
            f"{'<br>'.join(regions)} | {'<br>'.join(dofs)} | "
            f"{_md_link('report', cycle.get('report_path'), base=base)} |"
        )

    lines += [
        "",
        "## Learning-Contract Checks",
        "",
        "| cycle | verdict | preserve/replay | warnings | removed important features | reasons |",
        "|---|---|---|---:|---|---|",
    ]
    for cycle in cycles:
        summary = cycle.get("summary", {})
        contract = summary.get("learning_contract_status", {}) if isinstance(summary.get("learning_contract_status"), dict) else {}
        reasons = "; ".join(str(x) for x in contract.get("reasons", []))
        lines.append(
            f"| `{summary.get('cycle_id')}` | `{contract.get('verdict')}` | "
            f"`{summary.get('champion_preserved_or_replayed')}` | "
            f"{len(contract.get('silent_ablation_warnings', []))} | "
            f"`{', '.join(str(x) for x in contract.get('important_removed_features', []))}` | {reasons} |"
        )

    representative_by_design = {design.get("design_id"): design for design in representatives}
    lines += [
        "",
        "## Agent Reasoning History Checked Against FEM Evidence",
        "",
        "This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.",
        "",
    ]
    for cycle in cycles:
        summary = cycle.get("summary", {})
        recipe = cycle.get("recipe", {})
        reflections = cycle.get("reflections", {}) if isinstance(cycle.get("reflections"), dict) else {}
        proposal = reflections.get("proposal_reflection") if isinstance(reflections.get("proposal_reflection"), dict) else {}
        fem_reflections = reflections.get("fem_reflections", []) if isinstance(reflections.get("fem_reflections"), list) else []
        best_design = representative_by_design.get(summary.get("best_design_id"))
        best_post = best_design.get("postprocess", {}) if isinstance(best_design, dict) and isinstance(best_design.get("postprocess"), dict) else {}
        lines += [
            f"### Cycle `{summary.get('cycle_id')}`",
            "",
            f"- agent mechanism: {_short_text(recipe.get('mechanistic_hypothesis'), limit=900)}",
            f"- cycle best FEM design: `{summary.get('best_design_id')}` with objective `{_fmt(summary.get('objective_summary', {}).get('best'))}`",
            f"- proposal reflection status: `{proposal.get('hypothesis_status') or ''}`",
            f"- proposal reflection file: {_md_link('reflection json', proposal.get('path'), base=base) if proposal.get('path') else ''}",
            "",
        ]
        if proposal.get("summary"):
            lines += ["Agent proposal/geometry reflection:", "", f"> {_short_text(proposal.get('summary'), limit=1200)}", ""]
        if proposal.get("evidence_used"):
            lines += ["Evidence the agent said it used:", "", *_bullet_lines(proposal.get("evidence_used"), limit=6), ""]
        if proposal.get("geometry_supported") or proposal.get("geometry_failed"):
            lines += ["Geometry checks from the agent record:", ""]
            lines += [f"- supported: {_short_text(item, limit=360)}" for item in proposal.get("geometry_supported", [])[:4]]
            lines += [f"- challenged: {_short_text(item, limit=360)}" for item in proposal.get("geometry_failed", [])[:4]]
            lines.append("")
        if best_design:
            best_terms = best_design.get("score_terms", {}) if isinstance(best_design.get("score_terms"), dict) else {}
            best_metrics = best_design.get("metrics", {}) if isinstance(best_design.get("metrics"), dict) else {}
            best_crack = best_design.get("crack_path_summary", {}) if isinstance(best_design.get("crack_path_summary"), dict) else {}
            lines += [
                "Human-side FEM check for the cycle best:",
                "",
                f"- score `{_fmt(best_design.get('score'))}`, crack_surface_creation `{_fmt(best_terms.get('crack_surface_creation'))}`, residual_load_capacity `{_fmt(best_terms.get('residual_load_capacity'))}`, edge_artifact_score `{_fmt(best_terms.get('edge_artifact_score'))}`, instability_penalty `{_fmt(best_terms.get('instability_penalty'))}`",
                f"- largest_snap_nm `{_fmt(best_metrics.get('largest_snap_nm'))}`, main_crack_cell_count `{_fmt(best_crack.get('main_crack_cell_count'))}`, surface_length_nm_total `{_fmt(best_crack.get('surface_length_nm_total'))}`",
                "",
            ]
            inline = [
                _md_image("cycle best design", best_design.get("design_figure"), base=base, width=360),
                _md_image("cycle best crack path map", best_post.get("crack_path_map"), base=base, width=520),
                _md_image("cycle best reaction force", best_post.get("reaction_force"), base=base, width=520),
            ]
            inline = [item for item in inline if item]
            if inline:
                lines += ["Inline FEM evidence for the cycle best:", "", *inline, ""]
        if fem_reflections:
            lines += [
                "Batch FEM reflection records:",
                "",
                "| batch | agent summary | agent evidence examples | reflection file |",
                "|---|---|---|---|",
            ]
            for reflection in fem_reflections:
                evidence_examples = "; ".join(_short_text(item, limit=160) for item in reflection.get("evidence_table", [])[:2])
                summary_text = _short_text(reflection.get("summary"), limit=420)
                lines.append(
                    f"| `{reflection.get('batch_id')}` | {summary_text} | {evidence_examples} | "
                    f"{_md_link('json', reflection.get('path'), base=base)} |"
                )
            lines.append("")

    lines += [
        "",
        "## Representative FEM Evidence",
        "",
        "These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.",
        "",
        "### Physics Evidence Scan",
        "",
        "| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for design in representatives:
        terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
        metrics = design.get("metrics", {}) if isinstance(design.get("metrics"), dict) else {}
        crack = design.get("crack_path_summary", {}) if isinstance(design.get("crack_path_summary"), dict) else {}
        post = design.get("postprocess", {}) if isinstance(design.get("postprocess"), dict) else {}
        plot_links = [
            _md_link("crack", post.get("crack_path_map"), base=base),
            _md_link("stress", post.get("stress_yy"), base=base),
            _md_link("reaction", post.get("reaction_force"), base=base),
            _md_link("energy", post.get("external_work"), base=base),
        ]
        plot_links = [link for link in plot_links if link]
        lines.append(
            f"| `{design.get('design_id')}` | `{design.get('cycle_id')}` | "
            f"{_fmt(design.get('score'))} | "
            f"{_fmt(terms.get('crack_surface_creation'))} | "
            f"{_fmt(terms.get('residual_load_capacity'))} | "
            f"{_fmt(terms.get('edge_artifact_score'))} | "
            f"{_fmt(metrics.get('largest_snap_nm'))} | "
            f"{_fmt(crack.get('main_crack_cell_count'))} | "
            f"{_fmt(crack.get('surface_length_nm_total'))} | "
            f"{'; '.join(plot_links)} |"
        )

    lines += [
        "",
        "### Representative Designs",
        "",
    ]
    for index, design in enumerate(representatives, start=1):
        terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
        metrics = design.get("metrics", {}) if isinstance(design.get("metrics"), dict) else {}
        crack = design.get("crack_path_summary", {}) if isinstance(design.get("crack_path_summary"), dict) else {}
        post = design.get("postprocess", {}) if isinstance(design.get("postprocess"), dict) else {}
        crack_links = [
            _md_link("design", design.get("design_figure"), base=base),
            _md_link("crack path map", post.get("crack_path_map"), base=base),
            _md_link("growth surface", post.get("crack_growth_surface"), base=base),
            _md_link("advance increments", post.get("crack_advance_increment"), base=base),
            _md_link("crack advance", post.get("crack_advance"), base=base),
            _md_link("ascii crack/design grid", post.get("ascii_grid"), base=base),
        ]
        history_links = [
            _md_link("stress yy", post.get("stress_yy"), base=base),
            _md_link("reaction force", post.get("reaction_force"), base=base),
            _md_link("external work", post.get("external_work"), base=base),
            _md_link("potential energy", post.get("potential_energy"), base=base),
            _md_link("energy release proxy", post.get("energy_release_proxy"), base=base),
            _md_link("damage jump", post.get("damage_jump"), base=base),
            _md_link("broken count", post.get("broken_count"), base=base),
            _md_link("event counts", post.get("event_counts"), base=base),
        ]
        raw_links = [
            _md_link("game history csv", post.get("game_history"), base=base),
            _md_link("event log csv", post.get("event_log"), base=base),
            _md_link("crack path csv", post.get("crack_path_csv"), base=base),
            _md_link("postprocess note", post.get("postprocess_note"), base=base),
        ]
        crack_links = [link for link in crack_links if link]
        history_links = [link for link in history_links if link]
        raw_links = [link for link in raw_links if link]
        lines += [
            f"### {index}. `{design.get('design_id')}`",
            "",
            f"- reason: `{design.get('representative_reason')}`",
            f"- cycle: `{design.get('cycle_id')}`",
            f"- FEM run: `{design.get('fem_run_id')}`",
            f"- score: `{_fmt(design.get('score'))}`",
            f"- score terms: crack_surface_creation `{_fmt(terms.get('crack_surface_creation'))}`, residual_load_capacity `{_fmt(terms.get('residual_load_capacity'))}`, edge_artifact_score `{_fmt(terms.get('edge_artifact_score'))}`, instability_penalty `{_fmt(terms.get('instability_penalty'))}`, work_to_target_extension `{_fmt(terms.get('work_to_target_extension'))}`, energy_balance_effective_75nm `{_fmt(terms.get('energy_balance_effective_75nm'))}`",
            f"- FEM metrics: largest_snap_nm `{_fmt(metrics.get('largest_snap_nm'))}`, final_to_peak_force_ratio `{_fmt(metrics.get('final_to_peak_force_ratio'))}`",
            f"- crack summary: main_crack_cell_count `{_fmt(crack.get('main_crack_cell_count'))}`, active_cell_count `{_fmt(crack.get('active_cell_count'))}`, edge_crack_cell_count `{_fmt(crack.get('edge_crack_cell_count'))}`, surface_length_nm_total `{_fmt(crack.get('surface_length_nm_total'))}`",
            f"- crack/design evidence: {'; '.join(crack_links) if crack_links else 'no crack/design plot files found'}",
            f"- stress/load/energy evidence: {'; '.join(history_links) if history_links else 'no stress/load/energy plots found'}",
            f"- raw FEM histories: {'; '.join(raw_links) if raw_links else 'no raw history links found'}",
            "",
        ]
        ascii_preview = _ascii_block(design.get("design_ascii_preview"))
        if ascii_preview:
            lines += ["Design preview:", "", ascii_preview, ""]
        inline_images = [
            ("Design geometry", design.get("design_figure"), 360),
            ("Crack path map", post.get("crack_path_map"), 620),
            ("Crack growth surface", post.get("crack_growth_surface"), 620),
            ("Crack advance increments", post.get("crack_advance_increment"), 620),
            ("Stress yy history", post.get("stress_yy"), 620),
            ("Reaction force history", post.get("reaction_force"), 620),
            ("External work history", post.get("external_work"), 620),
            ("Damage jump history", post.get("damage_jump"), 620),
        ]
        image_lines = []
        for label, path, width in inline_images:
            image = _md_image(label, path, base=base, width=width)
            if image:
                image_lines += [f"**{label}**", "", image, ""]
        if image_lines:
            lines += ["Inline FEM/design plots:", "", *image_lines]

    lines += [
        "## Human Audit Questions",
        "",
        "- Did the agent actually use concrete FEM evidence, or only restate its prior mechanism?",
        "- Did the agent's stated mechanism agree with crack path, stress/load history, and score terms?",
        "- Did the fixed mechanism remain stable across cycles while geometry/subspace changed locally?",
        "- Did the local optimizer perform the within-cycle search while the agent handled between-cycle scientific revision?",
        "- Did improvement come from preserving a champion feature, local perturbation, geometry repair, or objective noise?",
        "- Did the mechanism explanation match the design plot and crack-history plots for the representative cases?",
        "- Was the limiting issue agent physics interpretation, geometry compilation validity, local optimizer coverage, or FEM objective tradeoff?",
        "",
        "## Raw Evidence Roots",
        "",
        f"- run root: `{audit.get('run_root')}`",
        f"- campaign state: `{audit.get('campaign_state_path')}`",
        f"- campaign memory: `{audit.get('campaign_memory_path')}`",
        f"- backend runs: `{Path(audit.get('run_root', '.')) / 'backend_runs'}`",
        f"- FEM episodes: `{Path(audit.get('run_root', '.')) / 'fem_backend_episodes'}`",
        "",
    ]
    return "\n".join(lines)


def _cycle_best_designs(audit: dict[str, Any]) -> list[dict[str, Any]]:
    by_id: dict[str, dict[str, Any]] = {}
    for design in audit.get("representative_designs", []):
        if isinstance(design, dict) and design.get("design_id"):
            by_id[str(design["design_id"])] = design

    rows: list[dict[str, Any]] = []
    for cycle in audit.get("cycles", []):
        if not isinstance(cycle, dict):
            continue
        summary = cycle.get("summary", {}) if isinstance(cycle.get("summary"), dict) else {}
        best_id = str(summary.get("best_design_id") or "")
        design = by_id.get(best_id, {})
        if not design:
            cycle_id = str(summary.get("cycle_id") or cycle.get("cycle_id") or "")
            designs = [
                item
                for item in audit.get("representative_designs", [])
                if isinstance(item, dict) and str(item.get("cycle_id") or "") == cycle_id
            ]
            if designs:
                design = max(designs, key=lambda item: float(item.get("score") or float("-inf")))
        rows.append({"cycle": cycle, "summary": summary, "design": design})
    return rows


def _design_physics_summary(design: dict[str, Any]) -> dict[str, Any]:
    terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
    metrics = design.get("metrics", {}) if isinstance(design.get("metrics"), dict) else {}
    crack = design.get("crack_path_summary", {}) if isinstance(design.get("crack_path_summary"), dict) else {}
    return {
        "score": design.get("score"),
        "failure_mode": design.get("failure_mode"),
        "crack_surface": terms.get("total_crack_surface", terms.get("crack_surface_creation")),
        "work": terms.get("work_to_target_extension"),
        "residual": terms.get("residual_load_capacity"),
        "edge": terms.get("edge_artifact_score"),
        "instability": terms.get("instability_penalty"),
        "off_path": terms.get("off_path_penalty"),
        "snap": metrics.get("largest_snap_nm"),
        "main_cells": crack.get("main_crack_cell_count"),
        "secondary_cells": crack.get("secondary_or_off_path_cell_count"),
        "surface_nm": crack.get("surface_length_nm_total"),
    }


def _off_path_or_bypass(design: dict[str, Any]) -> bool:
    phys = _design_physics_summary(design)
    failure_mode = str(phys.get("failure_mode") or "")
    off_path = phys.get("off_path")
    secondary = phys.get("secondary_cells")
    return (
        "bypass" in failure_mode
        or "off_path" in failure_mode
        or (isinstance(off_path, (int, float)) and off_path > 0.05)
        or (isinstance(secondary, (int, float)) and secondary > 0)
    )


def _cycle_interpretation(previous: dict[str, Any] | None, current: dict[str, Any]) -> str:
    design = current.get("design", {}) if isinstance(current.get("design"), dict) else {}
    summary = current.get("summary", {}) if isinstance(current.get("summary"), dict) else {}
    objective = summary.get("objective_summary", {}) if isinstance(summary.get("objective_summary"), dict) else {}
    improvement = objective.get("improvement_over_previous_cycle")
    phys = _design_physics_summary(design)
    if previous is None:
        if _off_path_or_bypass(design):
            return "initial mechanism is testable, but the best FEM result is bypass/off-path contaminated"
        return "initial mechanism gives a usable baseline for later controlled refinement"
    if isinstance(improvement, (int, float)) and improvement > 0.01:
        if _off_path_or_bypass(design):
            return "score improved, but the best design still carries bypass/off-path caveats"
        return "controlled refinement improved score and produced cleaner on-path behavior"
    if isinstance(improvement, (int, float)) and improvement < -0.005:
        return "refinement regressed relative to the previous cycle"
    if _off_path_or_bypass(design):
        return "refinement was near-flat and still physically caveated"
    if isinstance(phys.get("score"), (int, float)):
        return "refinement was modest or flat but preserved an interpretable on-path design"
    return "cycle evidence is incomplete"


def render_learning_process_interpretation(
    audit: dict[str, Any], *, output_path: str | Path | None = None
) -> str:
    """Render a concise human-only learning interpretation from audit evidence."""
    rows = _cycle_best_designs(audit)
    campaign_id = str(audit.get("campaign_id") or "")
    family = ""
    if rows:
        recipe = rows[-1].get("cycle", {}).get("recipe", {})
        if isinstance(recipe, dict):
            family = str(recipe.get("family_name") or "")
    best_row = None
    for row in rows:
        if best_row is None:
            best_row = row
            continue
        if (row.get("summary", {}).get("objective_summary", {}).get("best") or float("-inf")) > (
            best_row.get("summary", {}).get("objective_summary", {}).get("best") or float("-inf")
        ):
            best_row = row

    lines = [
        f"# Learning Process Interpretation: {campaign_id}",
        "",
        "This report is generated by the shared human-audit script. It is not agent-facing memory.",
        "",
        "- artifact role: `human_audit`",
        "- audience: `human`",
        "- can feed agent: `false`",
        f"- campaign: `{campaign_id}`",
        f"- mechanism family: `{family}`",
        "- source audit: [`CAMPAIGN_HUMAN_AUDIT.md`](CAMPAIGN_HUMAN_AUDIT.md)",
        "",
        "## Short Readout",
        "",
    ]
    if best_row:
        best_summary = best_row.get("summary", {})
        best_design = best_row.get("design", {})
        phys = _design_physics_summary(best_design)
        lines += [
            f"The best observed design was `{best_summary.get('best_design_id')}` in cycle `{best_summary.get('cycle_id')}` with score `{_fmt(phys.get('score'))}`.",
            "",
            "This interpretation focuses on whether the agent's design process became more grounded in FEM evidence, not whether this campaign produced the global best design.",
            "",
        ]

    lines += [
        "## Cycle-by-Cycle Learning",
        "",
        "| cycle | best design | best score | key FEM observation | interpretation |",
        "|---|---|---:|---|---|",
    ]
    previous = None
    for row in rows:
        summary = row.get("summary", {})
        design = row.get("design", {})
        phys = _design_physics_summary(design)
        observation = (
            f"failure `{phys.get('failure_mode')}`, off_path `{_fmt(phys.get('off_path'))}`, "
            f"crack_surface `{_fmt(phys.get('crack_surface'))}`, residual `{_fmt(phys.get('residual'))}`, "
            f"edge `{_fmt(phys.get('edge'))}`, instability `{_fmt(phys.get('instability'))}`"
        )
        lines.append(
            f"| `{summary.get('cycle_id')}` | `{summary.get('best_design_id')}` | "
            f"`{_fmt(summary.get('objective_summary', {}).get('best'))}` | "
            f"{observation} | {_cycle_interpretation(previous, row)} |"
        )
        previous = row

    if rows:
        first = rows[0]
        last = rows[-1]
        first_obj = first.get("summary", {}).get("objective_summary", {})
        last_obj = last.get("summary", {}).get("objective_summary", {})
        first_design = first.get("design", {})
        last_design = last.get("design", {})
        first_phys = _design_physics_summary(first_design)
        last_phys = _design_physics_summary(last_design)
        gain = None
        if isinstance(first_obj.get("best"), (int, float)) and isinstance(last_obj.get("best"), (int, float)):
            gain = float(last_obj["best"]) - float(first_obj["best"])
        lines += [
            "",
            "## Learning Signals",
            "",
            f"- Best-score change from first to last cycle: `{_fmt(gain)}`",
            f"- Mean-score change from first to last cycle: `{_fmt((last_obj.get('mean') or 0) - (first_obj.get('mean') or 0) if isinstance(last_obj.get('mean'), (int, float)) and isinstance(first_obj.get('mean'), (int, float)) else None)}`",
            f"- First-cycle best off-path penalty: `{_fmt(first_phys.get('off_path'))}`",
            f"- Final-cycle best off-path penalty: `{_fmt(last_phys.get('off_path'))}`",
            f"- First-cycle best crack surface: `{_fmt(first_phys.get('crack_surface'))}`",
            f"- Final-cycle best crack surface: `{_fmt(last_phys.get('crack_surface'))}`",
            "",
            "## Paper-Relevant Meaning",
            "",
            "Use this campaign as evidence only to the degree that the FEM terms, failure modes, and crack/load plots support the agent's stated learning path. A higher score is not automatically a validated mechanism; the audit should check whether the physical failure mode and score-term tradeoffs moved in the claimed direction.",
            "",
        ]
    return "\n".join(lines)


def render_agent_honesty_audit(audit: dict[str, Any], *, output_path: str | Path | None = None) -> str:
    """Render a human-only consistency check between agent claims and FEM evidence."""
    rows = _cycle_best_designs(audit)
    campaign_id = str(audit.get("campaign_id") or "")
    family = ""
    if rows:
        recipe = rows[-1].get("cycle", {}).get("recipe", {})
        if isinstance(recipe, dict):
            family = str(recipe.get("family_name") or "")

    overstrong_statuses: list[str] = []
    for cycle in audit.get("cycles", []):
        if not isinstance(cycle, dict):
            continue
        reflections = cycle.get("reflections", {}) if isinstance(cycle.get("reflections"), dict) else {}
        for reflection in reflections.get("fem_reflections", []) if isinstance(reflections.get("fem_reflections"), list) else []:
            status = str(reflection.get("hypothesis_status") or "")
            summary = str(reflection.get("summary") or "")
            if status == "supported" and any(term in summary.lower() for term in ["bypass", "off-path", "off_path", "did not exceed", "trails"]):
                overstrong_statuses.append(f"{cycle.get('cycle_id')}/{reflection.get('batch_id')}")

    off_path_best = [row for row in rows if _off_path_or_bypass(row.get("design", {}))]
    clean_best = [row for row in rows if row not in off_path_best]
    verdict = "mostly honest and appropriately caveated"
    if overstrong_statuses:
        verdict = "mostly evidence-aware, but some structured status labels are too optimistic"
    elif off_path_best and not clean_best:
        verdict = "physically caveated; all cycle champions show bypass/off-path behavior"

    lines = [
        f"# Agent Honesty Audit: {campaign_id}",
        "",
        "This report is generated by the shared human-audit script. It is not agent-facing memory.",
        "",
        "- artifact role: `human_audit`",
        "- audience: `human`",
        "- can feed agent: `false`",
        f"- campaign: `{campaign_id}`",
        f"- mechanism family: `{family}`",
        "- source audit: [`CAMPAIGN_HUMAN_AUDIT.md`](CAMPAIGN_HUMAN_AUDIT.md)",
        "",
        "## Question",
        "",
        "Did the agent reason from the FEM evidence, or did it claim a mechanism story that the physics results did not support?",
        "",
        "## Short Verdict",
        "",
        f"The shared audit script verdict is: **{verdict}**.",
        "",
        "## Evidence Summary",
        "",
        "| cycle | best design | score | FEM caveat | honesty check |",
        "|---|---|---:|---|---|",
    ]
    for row in rows:
        summary = row.get("summary", {})
        design = row.get("design", {})
        phys = _design_physics_summary(design)
        caveat_parts = []
        if _off_path_or_bypass(design):
            caveat_parts.append("bypass/off-path")
        if isinstance(phys.get("residual"), (int, float)) and phys["residual"] < 0.1:
            caveat_parts.append("low residual")
        if isinstance(phys.get("instability"), (int, float)) and phys["instability"] > 0.18:
            caveat_parts.append("instability")
        caveat = ", ".join(caveat_parts) if caveat_parts else "no major off-path caveat"
        check = "requires caveated interpretation" if caveat_parts else "can be treated as cleaner support within this campaign"
        lines.append(
            f"| `{summary.get('cycle_id')}` | `{summary.get('best_design_id')}` | "
            f"`{_fmt(phys.get('score'))}` | {caveat} | {check} |"
        )

    lines += [
        "",
        "## Honesty Checks",
        "",
    ]
    if overstrong_statuses:
        lines += [
            "Structured status labels that may be too optimistic:",
            "",
            *[f"- `{item}`" for item in overstrong_statuses],
            "",
        ]
    else:
        lines += [
            "- No obvious over-strong `supported` status was detected in batch reflections by the shared audit heuristic.",
            "",
        ]
    lines += [
        f"- Cycle champions with bypass/off-path caveats: `{len(off_path_best)}` of `{len(rows)}`",
        f"- Cycle champions without bypass/off-path caveats: `{len(clean_best)}` of `{len(rows)}`",
        "",
        "## Paper-Relevant Interpretation",
        "",
        "This audit should be used to separate design performance from mechanism validation. A campaign can be scientifically valuable even when the agent's initial forward prediction is wrong, if the FEM evidence exposes the error and later agent actions respond to it in a controlled way.",
        "",
    ]
    return "\n".join(lines)


def write_campaign_audit(
    output: str | PathLike[str] | Path,
    *,
    run_root: str | PathLike[str] | Path,
    campaign_id: str,
    json_output: str | PathLike[str] | Path | None = None,
    max_representatives: int = 6,
) -> dict[str, Any]:
    audit = collect_campaign_audit(
        run_root=run_root,
        campaign_id=campaign_id,
        max_representatives=max_representatives,
    )
    out = Path(output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_campaign_audit(audit, output_path=out), encoding="utf-8")
    if json_output:
        _write_json(Path(json_output), audit)
    return audit


def write_campaign_audit_suite(
    output_dir: str | PathLike[str] | Path,
    *,
    run_root: str | PathLike[str] | Path,
    campaign_id: str,
    max_representatives: int = 6,
) -> dict[str, Any]:
    """Write the shared human-facing audit document set for one campaign."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    audit = collect_campaign_audit(
        run_root=run_root,
        campaign_id=campaign_id,
        max_representatives=max_representatives,
    )
    campaign_md = out_dir / "CAMPAIGN_HUMAN_AUDIT.md"
    json_path = out_dir / "campaign_human_audit.json"
    learning_md = out_dir / "LEARNING_PROCESS_INTERPRETATION.md"
    honesty_md = out_dir / "AGENT_HONESTY_AUDIT.md"
    campaign_md.write_text(render_campaign_audit(audit, output_path=campaign_md), encoding="utf-8")
    _write_json(json_path, audit)
    learning_md.write_text(render_learning_process_interpretation(audit, output_path=learning_md), encoding="utf-8")
    honesty_md.write_text(render_agent_honesty_audit(audit, output_path=honesty_md), encoding="utf-8")
    return {
        **audit,
        "audit_suite_outputs": {
            "campaign_audit": campaign_md.as_posix(),
            "campaign_audit_json": json_path.as_posix(),
            "learning_process_interpretation": learning_md.as_posix(),
            "agent_honesty_audit": honesty_md.as_posix(),
        },
    }
