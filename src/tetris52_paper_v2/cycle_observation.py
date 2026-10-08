"""Cumulative within-cycle observation state for Tetris-52 paper v2."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .contracts import ARTIFACT_MEASURED_EVIDENCE, PROTOCOL_PREFIX, artifact_header, normalize_system_goal
from .goals import sort_by_goal
from .run_state import read_json, write_json


def _score_terms(item: dict[str, Any]) -> dict[str, Any]:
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


def _compact_design(item: dict[str, Any], *, batch_id: str) -> dict[str, Any]:
    return {
        "batch_id": batch_id,
        "variant_id": item.get("variant_id"),
        "design_id": item.get("design_id"),
        "source_variant_index": item.get("source_variant_index"),
        "status": item.get("status"),
        "objective_value": item.get("score"),
        "score_terms": _score_terms(item),
        "dof_state": item.get("dof_state", {}),
        "region_allocation": item.get("region_allocation", []),
        "design_ascii_preview": item.get("design_ascii_preview", []),
    }


def _rank_designs(designs: list[dict[str, Any]], system_goal: dict[str, Any]) -> list[dict[str, Any]]:
    ranked = sort_by_goal(designs, normalize_system_goal(system_goal))
    return [item for item in ranked if isinstance(item.get("score"), (int, float))]


def _feature_notes(best: dict[str, Any], worst: dict[str, Any]) -> dict[str, list[str]]:
    useful: list[str] = []
    suspect: list[str] = []
    if not best:
        return {"useful_features": useful, "suspect_features": suspect}
    terms = best.get("score_terms", {}) if isinstance(best.get("score_terms"), dict) else {}
    dof = best.get("dof_state", {}) if isinstance(best.get("dof_state"), dict) else {}
    if terms.get("total_crack_surface") == 1.0:
        useful.append("champion reaches normalized total_crack_surface=1.0")
    if terms.get("phase2_cluster_count") == 1:
        useful.append("champion keeps phase2_cluster_count=1")
    edge = terms.get("edge_artifact_score")
    if isinstance(edge, (int, float)):
        useful.append(f"champion edge_artifact_score={edge:.4g}")
    for name, value in sorted(dof.items()):
        if isinstance(value, dict) and "value" in value:
            useful.append(f"champion DOF {name}:{value.get('parameter')}={value.get('value')}")
    if worst:
        wterms = worst.get("score_terms", {}) if isinstance(worst.get("score_terms"), dict) else {}
        if isinstance(wterms.get("instability_penalty"), (int, float)):
            suspect.append(f"worst-case instability_penalty={wterms.get('instability_penalty'):.4g}")
        if isinstance(wterms.get("edge_artifact_score"), (int, float)):
            suspect.append(f"worst-case edge_artifact_score={wterms.get('edge_artifact_score'):.4g}")
    return {"useful_features": useful[:8], "suspect_features": suspect[:8]}


def update_cycle_observation_state(
    *,
    previous_state: dict[str, Any] | None,
    fem_feedback: dict[str, Any],
    batch_id: str,
    feedback_path: str | None = None,
) -> dict[str, Any]:
    """Update cumulative within-cycle evidence without authorizing redesign."""

    previous_state = previous_state if isinstance(previous_state, dict) else {}
    system_goal = normalize_system_goal(fem_feedback.get("system_goal", previous_state.get("system_goal"))).to_dict()
    current_designs = fem_feedback.get("selected_designs", [])
    current_designs = current_designs if isinstance(current_designs, list) else []
    current_ranked = _rank_designs(current_designs, system_goal)
    current_best = current_ranked[0] if current_ranked else {}
    current_worst = min(
        [item for item in current_designs if isinstance(item.get("score"), (int, float))],
        key=lambda item: float(item["score"]),
        default={},
    )

    batch_records = list(previous_state.get("batch_records", [])) if isinstance(previous_state.get("batch_records"), list) else []
    batch_records.append(
        {
            "batch_id": batch_id,
            "feedback_path": feedback_path,
            "evaluated_count": len(current_designs),
            "best_design": _compact_design(current_best, batch_id=batch_id) if current_best else {},
            "worst_design": _compact_design(current_worst, batch_id=batch_id) if current_worst else {},
        }
    )

    all_compact: list[dict[str, Any]] = []
    for record in batch_records:
        best = record.get("best_design")
        worst = record.get("worst_design")
        if isinstance(best, dict) and best.get("variant_id"):
            all_compact.append(best)
        if isinstance(worst, dict) and worst.get("variant_id"):
            all_compact.append(worst)
    for prior in previous_state.get("evaluated_representatives", []):
        if isinstance(prior, dict) and prior.get("variant_id"):
            all_compact.append(prior)
    for item in current_designs:
        if isinstance(item, dict) and item.get("variant_id"):
            all_compact.append(_compact_design(item, batch_id=batch_id))

    dedup: dict[str, dict[str, Any]] = {}
    for item in all_compact:
        key = str(item.get("variant_id") or item.get("design_id"))
        if key and key != "None":
            dedup[key] = item
    evaluated = list(dedup.values())
    objective_designs = [
        {
            **item,
            "score": item.get("objective_value"),
            "score_terms": item.get("score_terms", {}),
        }
        for item in evaluated
    ]
    ranked_all = _rank_designs(objective_designs, system_goal)
    champion_raw = ranked_all[0] if ranked_all else {}
    worst_raw = min(
        [item for item in objective_designs if isinstance(item.get("score"), (int, float))],
        key=lambda item: float(item["score"]),
        default={},
    )
    champion = dict(champion_raw)
    if champion:
        champion["objective_value"] = champion.pop("score", champion.get("objective_value"))
    worst = dict(worst_raw)
    if worst:
        worst["objective_value"] = worst.pop("score", worst.get("objective_value"))

    batch_best_scores = [
        record.get("best_design", {}).get("objective_value")
        for record in batch_records
        if isinstance(record.get("best_design", {}).get("objective_value"), (int, float))
    ]
    notes = _feature_notes(champion, worst)
    return {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_cycle_observation_state_v1",
            artifact_role=ARTIFACT_MEASURED_EVIDENCE,
            audience="agent",
            can_feed_agent=True,
        ),
        "purpose": (
            "Cumulative within-cycle observation record. It may inform later reflections and next-cycle memory, "
            "but it does not authorize geometry redesign inside the current cycle."
        ),
        "role_boundary": {
            "agent_design": "cycle_boundary_only",
            "optimizer_action": "select_batches_inside_fixed_compiled_subspace",
            "reflection_action": "record_and_interpret_evidence_only",
            "no_within_cycle_redesign": True,
        },
        "system_goal": system_goal,
        "batch_records": batch_records,
        "batch_best_scores": batch_best_scores,
        "current_cycle_champion": champion,
        "current_cycle_worst_case": worst,
        "evaluated_representatives": sorted(
            evaluated,
            key=lambda item: float(item.get("objective_value")) if isinstance(item.get("objective_value"), (int, float)) else -1e99,
            reverse=True,
        )[:12],
        "confirmed_useful_features": notes["useful_features"],
        "suspect_or_harmful_features": notes["suspect_features"],
    }


def read_cycle_observation(path: str | Path | None) -> dict[str, Any] | None:
    if not path or str(path) == "none":
        return None
    p = Path(path)
    if not p.exists():
        return None
    data = read_json(p)
    return data if isinstance(data, dict) else None


def write_cycle_observation(path: str | Path, state: dict[str, Any]) -> None:
    write_json(Path(path), state)
