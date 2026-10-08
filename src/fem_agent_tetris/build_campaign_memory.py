"""Build compact rolling memory for Tetris-52 agent campaigns."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .run_round import _experiment_root
from tetris52_paper_v2.contracts import normalize_system_goal
from tetris52_paper_v2.goals import sort_by_goal
from tetris52_paper_v2.learning_contract import build_learning_contract


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _split_paths(text: str | None) -> list[Path]:
    if not text or text == "none":
        return []
    return [Path(item.strip()).expanduser().resolve() for item in text.split(",") if item.strip() and item.strip() != "none"]


def _score(row: dict[str, Any]) -> float | None:
    value = row.get("score")
    return float(value) if isinstance(value, int | float) else None


def _compact_design(row: dict[str, Any]) -> dict[str, Any]:
    terms = row.get("score_terms", {}) if isinstance(row.get("score_terms"), dict) else {}
    metrics = row.get("metrics", {}) if isinstance(row.get("metrics"), dict) else {}
    summary = row.get("summary", {}) if isinstance(row.get("summary"), dict) else {}
    out = {
        "variant_id": row.get("variant_id") or row.get("design_id"),
        "design_id": row.get("design_id") or row.get("variant_id"),
        "source_run_id": row.get("source_run_id"),
        "source_round": row.get("source_round"),
        "source_variant_index": row.get("source_variant_index"),
        "source_feedback_index": row.get("source_feedback_index"),
        "source_feedback_file": row.get("source_feedback_file"),
        "status": row.get("status"),
        "score": row.get("score"),
        "failure_mode": row.get("failure_mode"),
        "score_terms": {
            key: terms.get(key)
            for key in (
                "total_crack_surface",
                "crack_surface_creation",
                "work_to_target_extension",
                "energy_balance_effective_75nm",
                "stable_crack_growth",
                "residual_load_capacity",
                "residual_load_capacity_raw",
                "instability_penalty",
                "edge_artifact_score",
                "off_path_penalty",
                "daughter_crack_score",
                "phase2_cluster_count",
            )
            if key in terms
        },
        "metrics": {
            key: metrics.get(key)
            for key in ("largest_snap_nm", "final_to_peak_force_ratio", "deleted_element_count")
            if key in metrics
        },
    }
    if "final_extension" in summary:
        out["final_extension"] = summary.get("final_extension")
    if isinstance(row.get("design_ascii_preview"), list):
        out["design_ascii_preview"] = row.get("design_ascii_preview")
    return out


def _source_round_record(root: Path, source_run: str, source_round: int) -> dict[str, Any]:
    round_dir = root / source_run / f"round_{source_round:03d}"
    recipe_path = round_dir / "agent_region_output.json"
    geometry_path = round_dir / "geometry_mock_feedback.json"
    payload_path = round_dir / "prompt" / "user_payload.json"
    recipe = _read_json(recipe_path) if recipe_path.exists() else {}
    geometry = _read_json(geometry_path) if geometry_path.exists() else {}
    payload = _read_json(payload_path) if payload_path.exists() else {}
    return {
        "source_run": source_run,
        "source_round": source_round,
        "round_dir": str(round_dir),
        "family_name": recipe.get("family_name"),
        "mechanistic_hypothesis": recipe.get("mechanistic_hypothesis"),
        "regions": recipe.get("regions", []),
        "design_dofs": recipe.get("design_dofs", []),
        "geometry_family_metrics": geometry.get("family_metrics", {}),
        "had_previous_round_evidence": bool(payload.get("previous_round_evidence")),
    }


def _previous_observations(previous_memory: dict[str, Any] | None) -> dict[str, Any]:
    if not previous_memory:
        return {}
    observations = previous_memory.get("observations")
    if isinstance(observations, dict):
        return observations
    return {
        "selected_designs": previous_memory.get("selected_designs", []),
        "rounds": previous_memory.get("rounds", []),
        "rankings": previous_memory.get("rankings", {}),
        "summary": previous_memory.get("summary", {}),
        "latest_batch_summaries": previous_memory.get("latest_batch_summaries", []),
    }


def _previous_agent_reflections(previous_memory: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not previous_memory:
        return []
    reflections = previous_memory.get("agent_reflections")
    if isinstance(reflections, list):
        return [row for row in reflections if isinstance(row, dict)]
    legacy = previous_memory.get("fem_reflections")
    if isinstance(legacy, list):
        return [row for row in legacy if isinstance(row, dict)]
    return []


def _previous_campaign_findings(previous_memory: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not previous_memory:
        return []
    findings = previous_memory.get("campaign_findings")
    if isinstance(findings, list):
        return [row for row in findings if isinstance(row, dict)]
    return []


def _previous_learning_state(previous_memory: dict[str, Any] | None) -> dict[str, Any]:
    if not previous_memory:
        return {}
    state = previous_memory.get("learning_state")
    return state if isinstance(state, dict) else {}


def _previous_source_files(previous_memory: dict[str, Any] | None) -> list[str]:
    if not previous_memory:
        return []
    provenance = previous_memory.get("provenance")
    if isinstance(provenance, dict) and isinstance(provenance.get("source_files"), list):
        return [str(path) for path in provenance["source_files"]]
    if isinstance(previous_memory.get("source_files"), list):
        return [str(path) for path in previous_memory["source_files"]]
    return []


def _same_source_round(row: dict[str, Any], *, source_run: str, source_round: int) -> bool:
    row_run = row.get("source_run_id", row.get("source_run"))
    row_round = row.get("source_round")
    return str(row_run) == str(source_run) and str(row_round) == str(source_round)


def _dedupe_records(records: list[dict[str, Any]], keys: tuple[str, ...]) -> list[dict[str, Any]]:
    seen: set[tuple[str, ...]] = set()
    out: list[dict[str, Any]] = []
    for record in records:
        key = tuple(str(record.get(field, "")) for field in keys)
        if key in seen:
            continue
        seen.add(key)
        out.append(record)
    return out


def _reflection_ledger_updates(reflection: dict[str, Any], *, source_run: str, source_reflection_file: str) -> list[dict[str, Any]]:
    updates = reflection.get("hypothesis_ledger_updates")
    if not isinstance(updates, list):
        return []
    out: list[dict[str, Any]] = []
    for index, item in enumerate(updates):
        if not isinstance(item, dict):
            continue
        out.append(
            {
                "claim": item.get("claim"),
                "evidence_for": item.get("evidence_for", []),
                "evidence_against": item.get("evidence_against", []),
                "status": item.get("status"),
                "action": item.get("action"),
                "source_run_id": source_run,
                "source_reflection_file": source_reflection_file,
                "source_update_index": index,
            }
        )
    return out


def _design_experiment_record(reflection: dict[str, Any], *, source_run: str, source_reflection_file: str) -> dict[str, Any] | None:
    experiment = reflection.get("next_design_experiment")
    if not isinstance(experiment, dict):
        return None
    return {
        "source_run_id": source_run,
        "source_reflection_file": source_reflection_file,
        "preserve_features": experiment.get("preserve_features", []),
        "perturb_features": experiment.get("perturb_features", []),
        "ablation_tests": experiment.get("ablation_tests", []),
        "continue_or_revise_reason": experiment.get("continue_or_revise_reason"),
    }


def build_memory(
    *,
    source_run: str,
    source_round: int,
    feedback_paths: list[Path],
    reflection_paths: list[Path],
    cycle_observation_path: Path | None,
    previous_memory: dict[str, Any] | None,
    max_cases: int,
    max_reflections: int,
    system_goal: str | dict[str, Any] | None = None,
) -> dict[str, Any]:
    root = _experiment_root()
    selected: list[dict[str, Any]] = []
    batch_summaries: list[dict[str, Any]] = []
    for batch_index, path in enumerate(feedback_paths):
        if not path.exists():
            raise SystemExit(f"missing feedback file: {path}")
        feedback = _read_json(path)
        designs = feedback.get("selected_designs", []) if isinstance(feedback, dict) else []
        if not isinstance(designs, list):
            designs = []
        scored = [_score(row) for row in designs if isinstance(row, dict)]
        scored = [value for value in scored if value is not None]
        for row in designs:
            if not isinstance(row, dict):
                continue
            enriched = dict(row)
            enriched["source_run_id"] = source_run
            enriched["source_round"] = source_round
            enriched["source_feedback_file"] = str(path)
            enriched["source_feedback_index"] = batch_index
            selected.append(enriched)
        batch_summaries.append(
            {
                "source_run_id": source_run,
                "source_feedback_index": batch_index,
                "source_feedback_file": str(path),
                "variant_count": len(designs),
                "ok_count": sum(1 for row in designs if isinstance(row, dict) and row.get("status") == "ok"),
                "best_score": max(scored) if scored else None,
                "worst_score": min(scored) if scored else None,
            }
        )

    previous_observations = _previous_observations(previous_memory)
    previous_selected = (
        previous_observations.get("selected_designs", []) if isinstance(previous_observations.get("selected_designs"), list) else []
    )
    previous_rounds = previous_observations.get("rounds", []) if isinstance(previous_observations.get("rounds"), list) else []
    previous_reflections = _previous_agent_reflections(previous_memory)
    previous_findings = _previous_campaign_findings(previous_memory)
    previous_learning = _previous_learning_state(previous_memory)
    source_files = _previous_source_files(previous_memory)
    previous_selected = [
        row
        for row in previous_selected
        if isinstance(row, dict) and not _same_source_round(row, source_run=source_run, source_round=source_round)
    ]
    previous_rounds = [
        row
        for row in previous_rounds
        if isinstance(row, dict) and not _same_source_round(row, source_run=source_run, source_round=source_round)
    ]
    previous_reflections = [
        row
        for row in previous_reflections
        if isinstance(row, dict) and str(row.get("source_run_id")) != str(source_run)
    ]
    cycle_observation = (
        _read_json(cycle_observation_path)
        if cycle_observation_path is not None and cycle_observation_path.exists()
        else None
    )
    goal = normalize_system_goal(
        system_goal
        or (previous_memory.get("system_goal") if isinstance(previous_memory, dict) else None)
        or "full_score"
    )

    all_selected = _dedupe_records(
        list(previous_selected) + [_compact_design(row) for row in selected],
        keys=("source_run_id", "source_round", "source_feedback_index", "variant_id"),
    )
    scored_cases = [row for row in all_selected if isinstance(_score(row), float)]
    best_by_score = sorted(scored_cases, key=lambda row: float(row["score"]), reverse=True)
    worst_by_score = sorted(scored_cases, key=lambda row: float(row["score"]))
    best_by_goal = sort_by_goal(scored_cases, goal)

    new_reflections = []
    new_ledger_entries: list[dict[str, Any]] = []
    new_design_experiments: list[dict[str, Any]] = []
    for index, path in enumerate(reflection_paths):
        if not path.exists():
            continue
        record = _read_json(path)
        reflection = record.get("reflection", record) if isinstance(record, dict) else {}
        if not isinstance(reflection, dict):
            continue
        new_reflections.append(
            {
                "source_run_id": source_run,
                "source_reflection_index": index,
                "source_reflection_file": str(path),
                "hypothesis_status": reflection.get("hypothesis_status"),
                "reflection_summary": reflection.get("reflection_summary"),
                "evidence_table": reflection.get("evidence_table", []),
                "champion_comparison": reflection.get("champion_comparison", []),
                "hypothesis_ledger_updates": reflection.get("hypothesis_ledger_updates", []),
                "next_design_experiment": reflection.get("next_design_experiment", {}),
                "next_round_updates": reflection.get("next_round_updates", []),
                "avoid_next_round": reflection.get("avoid_next_round", []),
            }
        )
        new_ledger_entries.extend(
            _reflection_ledger_updates(reflection, source_run=source_run, source_reflection_file=str(path))
        )
        experiment = _design_experiment_record(reflection, source_run=source_run, source_reflection_file=str(path))
        if experiment is not None:
            new_design_experiments.append(experiment)

    rounds = list(previous_rounds) + [_source_round_record(root, source_run, source_round)]
    fem_reflections = (list(previous_reflections) + new_reflections)[-max_reflections:]
    compact_cases = best_by_score[:max_cases]
    for row in worst_by_score[: min(5, max_cases)]:
        if row not in compact_cases:
            compact_cases.append(row)
    if not compact_cases:
        compact_cases = [row for row in all_selected if isinstance(row, dict)][:max_cases]
    summary = {
        "round_count": len(rounds),
        "selected_design_count": len(compact_cases),
        "archived_source_design_count": len(all_selected),
        "best_score": float(best_by_score[0]["score"]) if best_by_score else None,
        "worst_score": float(worst_by_score[0]["score"]) if worst_by_score else None,
        "latest_run": source_run,
        "latest_round": source_round,
    }
    rankings = {
        "best_by_score": best_by_score[: min(8, max_cases)],
        "worst_by_score": worst_by_score[:5],
        "best_by_system_goal": best_by_goal[: min(8, max_cases)],
    }
    observations = {
        "layer_role": "deterministic_measured_observations_only",
        "summary": summary,
        "rounds": rounds,
        "selected_designs": compact_cases,
        "rankings": rankings,
        "latest_batch_summaries": batch_summaries,
    }
    if isinstance(cycle_observation, dict):
        observations["latest_cycle_observation_state"] = cycle_observation
    previous_ledger = (
        previous_learning.get("hypothesis_ledger", [])
        if isinstance(previous_learning.get("hypothesis_ledger"), list)
        else []
    )
    previous_experiments = (
        previous_learning.get("design_experiment_history", [])
        if isinstance(previous_learning.get("design_experiment_history"), list)
        else []
    )
    previous_ledger = [
        row
        for row in previous_ledger
        if isinstance(row, dict) and str(row.get("source_run_id")) != str(source_run)
    ]
    previous_experiments = [
        row
        for row in previous_experiments
        if isinstance(row, dict) and str(row.get("source_run_id")) != str(source_run)
    ]
    learning_state = {
        "protocol": "tetris52_scientific_learning_state_v1",
        "role": (
            "Compact learning state for the next agent proposal. It keeps deterministic evidence "
            "separate from agent interpretation and requires preserve/perturb/ablate reasoning."
        ),
        "system_goal": goal.to_dict(),
        "global_champion": _compact_design(best_by_score[0]) if best_by_score else None,
        "goal_champion": _compact_design(best_by_goal[0]) if best_by_goal else None,
        "current_worst_case": _compact_design(worst_by_score[0]) if worst_by_score else None,
        "latest_cycle_observation_state": cycle_observation if isinstance(cycle_observation, dict) else None,
        "hypothesis_ledger": (list(previous_ledger) + new_ledger_entries)[-20:],
        "design_experiment_history": (list(previous_experiments) + new_design_experiments)[-12:],
        "latest_design_experiment": new_design_experiments[-1] if new_design_experiments else None,
        "reflection_discipline": [
            "Before revising geometry, compare against the global champion in this memory.",
            "Preserve champion features unless explicitly running an ablation.",
            "If removing a feature, name it in ablation_tests and state what FEM evidence would accept or reject the removal.",
            "A low-dimensional subspace is good; avoid collapsing it before evidence supports the simplification.",
        ],
    }
    learning_contract_source = {
        "protocol": "tetris52_campaign_memory_v2",
        "artifact_role": "agent_memory",
        "audience": "agent",
        "can_feed_agent": True,
        "system_goal": goal.to_dict(),
        "observations": observations,
        "learning_state": learning_state,
        "agent_reflections": fem_reflections,
    }
    learning_contract = build_learning_contract(learning_contract_source, system_goal=goal.to_dict())
    provenance = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_files": list(
            dict.fromkeys(
                list(source_files)
                + [str(path) for path in feedback_paths]
                + [str(path) for path in reflection_paths]
                + ([str(cycle_observation_path)] if cycle_observation_path is not None and cycle_observation_path.exists() else [])
            )
        ),
        "raw_feedback_files": [str(path) for path in feedback_paths],
        "raw_reflection_files": [str(path) for path in reflection_paths],
        "cycle_observation_file": str(cycle_observation_path) if cycle_observation_path is not None else None,
        "previous_memory_file_used": bool(previous_memory),
        "compaction_policy": {
            "max_cases": max_cases,
            "max_reflections": max_reflections,
            "case_selection": "Keep top-scoring cases plus a few worst cases as contrast; keep raw file paths for audit.",
            "learning_state": (
                "Keep a global champion, a hypothesis ledger from agent reflections, and a "
                "preserve/perturb/ablate design-experiment history."
            ),
        },
    }

    return {
        "protocol": "tetris52_campaign_memory_v2",
        "artifact_role": "agent_memory",
        "audience": "agent",
        "can_feed_agent": True,
        "evidence_type": "rolling_tetris52_fem_memory",
        "system_goal": goal.to_dict(),
        "agent_use_instruction": (
            "This memory separates deterministic FEM observations, agent interpretations, "
            "human-approved campaign findings, and provenance. Treat observations as facts; "
            "treat agent_reflections as interpretations; campaign_findings are empty unless "
            "a human or later curator explicitly adds them."
        ),
        "observations": observations,
        "learning_state": learning_state,
        "learning_contract": learning_contract,
        "agent_reflections": fem_reflections,
        "campaign_findings": previous_findings,
        "provenance": provenance,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-run", required=True)
    parser.add_argument("--source-round", type=int, default=0)
    parser.add_argument("--fem-feedback", required=True, help="Comma-separated tetris_fem_feedback.json files for the completed source run.")
    parser.add_argument("--fem-reflection", default="none", help="Comma-separated reflection_output.json files.")
    parser.add_argument("--cycle-observation", default="none", help="Optional cumulative cycle_observation_state.json.")
    parser.add_argument("--previous-memory", default="none")
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-cases", type=int, default=16)
    parser.add_argument("--max-reflections", type=int, default=8)
    parser.add_argument("--system-goal", default="full_score")
    args = parser.parse_args(argv)

    previous = None
    previous_paths = _split_paths(args.previous_memory)
    if previous_paths:
        if len(previous_paths) != 1:
            raise SystemExit("--previous-memory accepts one file")
        previous = _read_json(previous_paths[0])
    cycle_observation_paths = _split_paths(args.cycle_observation)
    if len(cycle_observation_paths) > 1:
        raise SystemExit("--cycle-observation accepts one file")
    memory = build_memory(
        source_run=args.source_run,
        source_round=args.source_round,
        feedback_paths=_split_paths(args.fem_feedback),
        reflection_paths=_split_paths(args.fem_reflection),
        cycle_observation_path=(cycle_observation_paths[0] if cycle_observation_paths else None),
        previous_memory=previous,
        max_cases=args.max_cases,
        max_reflections=args.max_reflections,
        system_goal=args.system_goal,
    )
    out = Path(args.output).expanduser().resolve()
    _write_json(out, memory)
    print(f"wrote Tetris campaign memory: {out}")
    print(f"round_count={memory['observations']['summary']['round_count']}")
    print(f"best_score={memory['observations']['summary']['best_score']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
