"""Campaign and cycle summaries for Tetris-52 paper v2."""

from __future__ import annotations

from typing import Any

from .contracts import ARTIFACT_CAMPAIGN_SUMMARY, PROTOCOL_PREFIX, artifact_header, normalize_system_goal
from .goals import metric_value, objective_value, sort_by_goal


def selected_designs_from_feedbacks(feedbacks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for batch_index, feedback in enumerate(feedbacks):
        selected = feedback.get("selected_designs", []) if isinstance(feedback, dict) else []
        if not isinstance(selected, list):
            continue
        for row in selected:
            if isinstance(row, dict):
                enriched = dict(row)
                enriched.setdefault("source_batch_index", batch_index)
                rows.append(enriched)
    return rows


def _champion_features_preserved(contract_eval: dict[str, Any], proposal_diff: dict[str, Any]) -> bool | None:
    verdict = contract_eval.get("verdict")
    reasons = contract_eval.get("reasons", [])
    if verdict is None:
        return None
    if isinstance(reasons, list) and any("No prior learning contract" in str(reason) for reason in reasons):
        return None
    if verdict == "contract_fail" or contract_eval.get("should_block_fem") is True:
        return False
    important_removed = proposal_diff.get("important_removed_features", [])
    silent_warnings = proposal_diff.get("silent_ablation_warnings", [])
    if important_removed or silent_warnings:
        return False
    if verdict in {"contract_pass", "contract_warning"}:
        return True
    return None


def build_cycle_summary(
    *,
    campaign_id: str,
    cycle_id: str,
    system_goal: str | dict[str, Any],
    compiled: dict[str, Any] | None = None,
    feedbacks: list[dict[str, Any]] | None = None,
    selections: list[dict[str, Any]] | None = None,
    geometry_feedback: dict[str, Any] | None = None,
    previous_cycle_summary: dict[str, Any] | None = None,
    stop_reason: str | None = None,
) -> dict[str, Any]:
    goal = normalize_system_goal(system_goal)
    feedbacks = feedbacks or []
    selections = selections or []
    rows = selected_designs_from_feedbacks(feedbacks)
    ranked = sort_by_goal(rows, goal)
    objective_values = [objective_value(row, goal) for row in rows]
    objective_values = [value for value in objective_values if value is not None]
    full_scores = [metric_value(row, "score") for row in rows]
    full_scores = [value for value in full_scores if value is not None]
    best = ranked[0] if ranked else {}
    previous_best = None
    if previous_cycle_summary:
        previous_best = previous_cycle_summary.get("objective_summary", {}).get("best")
    improvement = None
    if objective_values and isinstance(previous_best, (int, float)):
        current_best = objective_values[0] if len(objective_values) == 1 else (
            max(objective_values) if goal.maximize else min(objective_values)
        )
        improvement = current_best - float(previous_best)
        if not goal.maximize:
            improvement = -improvement
    roles = []
    for selection in selections:
        for record in selection.get("selection_records", []) if isinstance(selection, dict) else []:
            if isinstance(record, dict) and record.get("role"):
                roles.append(record["role"])
    scientific_roles = set(str(role) for role in roles)
    if "neighbor_of_current_best" in scientific_roles:
        scientific_roles.add("local_perturbation")
    if "coverage_anchor" in scientific_roles or "maximin_coverage" in scientific_roles:
        scientific_roles.add("diversity_guard")
    if any("ablation" in str(role).lower() for role in roles):
        scientific_roles.add("ablation_probe")
    if any("champion" in str(role).lower() for role in roles):
        scientific_roles.add("champion_replay")
    valid_count = None
    variant_count = None
    if compiled:
        family = compiled.get("family_metrics", {}) if isinstance(compiled.get("family_metrics"), dict) else {}
        valid_count = family.get("valid_variant_count")
        variant_count = family.get("variant_count")
    contract_eval = {}
    proposal_diff = {}
    if isinstance(geometry_feedback, dict):
        contract_eval = geometry_feedback.get("learning_contract_evaluation", {})
        if not isinstance(contract_eval, dict):
            contract_eval = {}
        proposal_diff = geometry_feedback.get("proposal_memory_diff", {})
        if not isinstance(proposal_diff, dict):
            proposal_diff = {}
    champion_replayed = any("champion" in str(role).lower() for role in roles)
    champion_features_preserved = _champion_features_preserved(contract_eval, proposal_diff)
    champion_preserved_or_replayed = bool(champion_replayed or champion_features_preserved)
    return {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_cycle_summary_v1",
            artifact_role=ARTIFACT_CAMPAIGN_SUMMARY,
            audience="runner",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "system_goal": goal.to_dict(),
        "compiled_variant_count": variant_count,
        "valid_compiled_variant_count": valid_count,
        "evaluated_variant_count": len(rows),
        "objective_summary": {
            "primary_metric": goal.primary_metric,
            "best": (max(objective_values) if goal.maximize else min(objective_values)) if objective_values else None,
            "mean": sum(objective_values) / len(objective_values) if objective_values else None,
            "worst": (min(objective_values) if goal.maximize else max(objective_values)) if objective_values else None,
            "improvement_over_previous_cycle": improvement,
        },
        "full_score_summary": {
            "best": max(full_scores) if full_scores else None,
            "mean": sum(full_scores) / len(full_scores) if full_scores else None,
            "worst": min(full_scores) if full_scores else None,
        },
        "best_design_id": best.get("design_id") or best.get("variant_id"),
        "batch_selection_roles": sorted(scientific_roles),
        "champion_replayed": champion_replayed,
        "champion_features_preserved": champion_features_preserved,
        "champion_preserved_or_replayed": champion_preserved_or_replayed,
        "learning_contract_status": {
            "verdict": contract_eval.get("verdict"),
            "should_block_fem": contract_eval.get("should_block_fem"),
            "reasons": contract_eval.get("reasons", []),
            "silent_ablation_warnings": proposal_diff.get("silent_ablation_warnings", []),
            "important_removed_features": proposal_diff.get("important_removed_features", []),
            "champion_replayed": champion_replayed,
            "champion_features_preserved": champion_features_preserved,
        },
        "stop_reason": stop_reason,
    }


def campaign_improvement_status(cycle_summaries: list[dict[str, Any]]) -> str:
    values = [
        row.get("objective_summary", {}).get("best")
        for row in cycle_summaries
        if isinstance(row.get("objective_summary"), dict)
    ]
    values = [float(value) for value in values if isinstance(value, (int, float))]
    if len(values) < 2:
        return "inconclusive"
    delta = values[-1] - values[0]
    if delta > 0.01:
        return "improved"
    if delta < -0.01:
        return "regressed"
    return "flat"
