"""Finite-subspace batch optimizer for Tetris-52 variants.

The optimizer is deliberately modest: it never creates geometry and never
changes the agent-declared recipe. It only orders/selects already compiled,
valid variants inside the current subspace.
"""

from __future__ import annotations

import math
from typing import Any

from .feedback import hamming_distance


def _cell_set(variant: dict[str, Any]) -> set[tuple[int, int]]:
    return {(int(x), int(y)) for x, y in variant.get("phase2_cells", [])}


def _flatten_dof_state(variant: dict[str, Any]) -> dict[str, Any]:
    flat: dict[str, Any] = {}
    state = variant.get("dof_state") if isinstance(variant.get("dof_state"), dict) else {}
    for name, value in sorted(state.items()):
        if isinstance(value, dict):
            if "value" in value:
                flat[name] = value["value"]
            elif "dx" in value or "dy" in value:
                flat[f"{name}.dx"] = value.get("dx", 0)
                flat[f"{name}.dy"] = value.get("dy", 0)
            else:
                for key, item in sorted(value.items()):
                    if isinstance(item, (int, float, str, bool)):
                        flat[f"{name}.{key}"] = item
        elif isinstance(value, (int, float, str, bool)):
            flat[name] = value
    return flat


def _dof_ranges(variants: list[dict[str, Any]]) -> dict[str, tuple[float, float]]:
    values: dict[str, list[float]] = {}
    for variant in variants:
        for key, value in _flatten_dof_state(variant).items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                values.setdefault(key, []).append(float(value))
    return {key: (min(items), max(items)) for key, items in values.items() if items}


def dof_distance(a: dict[str, Any], b: dict[str, Any], ranges: dict[str, tuple[float, float]] | None = None) -> float:
    """Distance between variants in the agent-declared DOF space."""
    left = _flatten_dof_state(a)
    right = _flatten_dof_state(b)
    keys = sorted(set(left) | set(right))
    if not keys:
        return float(hamming_distance(_cell_set(a), _cell_set(b)))
    ranges = ranges or {}
    total = 0.0
    for key in keys:
        av = left.get(key)
        bv = right.get(key)
        if isinstance(av, (int, float)) and isinstance(bv, (int, float)) and not isinstance(av, bool) and not isinstance(bv, bool):
            lo, hi = ranges.get(key, (min(float(av), float(bv)), max(float(av), float(bv))))
            scale = max(1.0, hi - lo)
            total += ((float(av) - float(bv)) / scale) ** 2
        else:
            total += 0.0 if av == bv else 1.0
    return math.sqrt(total)


def _normalized_hamming(a: dict[str, Any], b: dict[str, Any]) -> float:
    cells_a = _cell_set(a)
    cells_b = _cell_set(b)
    denom = max(1, len(cells_a | cells_b))
    return hamming_distance(cells_a, cells_b) / denom


def _combined_distance(a: dict[str, Any], b: dict[str, Any], ranges: dict[str, tuple[float, float]]) -> float:
    return dof_distance(a, b, ranges) + 0.15 * _normalized_hamming(a, b)


def _evaluated_from_feedback(feedback: dict[str, Any]) -> list[dict[str, Any]]:
    selected = feedback.get("selected_designs")
    if isinstance(selected, list):
        return [item for item in selected if isinstance(item, dict)]
    rankings = feedback.get("rankings") if isinstance(feedback.get("rankings"), dict) else {}
    ranked = rankings.get("best_by_score")
    if isinstance(ranked, list):
        return [item for item in ranked if isinstance(item, dict)]
    return []


def evaluated_records_from_feedbacks(feedbacks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    for feedback in feedbacks:
        for item in _evaluated_from_feedback(feedback):
            variant_id = str(item.get("variant_id") or item.get("design_id") or "")
            if variant_id and variant_id not in seen:
                records.append(item)
                seen.add(variant_id)
    return records


def _batch_scores(feedback: dict[str, Any], valid_ids: set[str]) -> list[float]:
    scores: list[float] = []
    for item in _evaluated_from_feedback(feedback):
        if _variant_id(item) in valid_ids and isinstance(item.get("score"), (int, float)):
            scores.append(float(item["score"]))
    return scores


def subspace_search_status(
    expanded: dict[str, Any],
    *,
    feedbacks: list[dict[str, Any]] | None = None,
    batch_size: int = 5,
    max_batches: int = 3,
    max_evals: int | None = None,
    min_improvement: float = 0.01,
    patience: int = 2,
) -> dict[str, Any]:
    """Return whether another FEM batch should be selected for this subspace."""
    valid = [variant for variant in expanded.get("variants", []) if variant.get("valid")]
    valid_ids = {str(variant["variant_id"]) for variant in valid}
    feedbacks = feedbacks or []
    evaluated = evaluated_records_from_feedbacks(feedbacks)
    evaluated_ids = {_variant_id(item) for item in evaluated if _variant_id(item) in valid_ids}
    max_evals = max_evals if max_evals is not None else max_batches * batch_size

    batch_best_scores: list[float | None] = []
    cumulative_best_scores: list[float] = []
    current_best: float | None = None
    for feedback in feedbacks:
        scores = _batch_scores(feedback, valid_ids)
        batch_best = max(scores) if scores else None
        batch_best_scores.append(batch_best)
        if batch_best is not None and (current_best is None or batch_best > current_best):
            current_best = batch_best
        if current_best is not None:
            cumulative_best_scores.append(current_best)

    improvements: list[float] = []
    for before, after in zip(cumulative_best_scores, cumulative_best_scores[1:]):
        improvements.append(after - before)
    ineffective_recent = 0
    for delta in reversed(improvements):
        if delta < min_improvement:
            ineffective_recent += 1
        else:
            break

    stop_reasons: list[str] = []
    if not valid:
        stop_reasons.append("no_valid_variants")
    elif len(evaluated_ids) >= len(valid):
        stop_reasons.append("exhausted_subspace")
    if len(feedbacks) >= max_batches:
        stop_reasons.append("max_batches_reached")
    if len(evaluated_ids) >= max_evals:
        stop_reasons.append("max_evals_reached")
    if patience > 0 and ineffective_recent >= patience:
        stop_reasons.append("no_effective_improvement")

    if "no_valid_variants" in stop_reasons:
        conclusion = "no_valid_compiled_subspace"
    elif "exhausted_subspace" in stop_reasons:
        conclusion = "exact_subspace_complete"
    elif stop_reasons:
        conclusion = "best_observed_under_budget"
    else:
        conclusion = "continue_search"

    return {
        "protocol": "tetris_finite_subspace_stop_rule_v1",
        "should_continue": not stop_reasons,
        "stop_reasons": stop_reasons,
        "conclusion": conclusion,
        "valid_variant_count": len(valid),
        "evaluated_valid_count": len(evaluated_ids),
        "remaining_valid_count": max(0, len(valid) - len(evaluated_ids)),
        "batches_completed": len(feedbacks),
        "batch_size": batch_size,
        "max_batches": max_batches,
        "max_evals": max_evals,
        "min_improvement": min_improvement,
        "patience": patience,
        "ineffective_recent_batches": ineffective_recent,
        "batch_best_scores": batch_best_scores,
        "cumulative_best_scores": cumulative_best_scores,
        "best_score_observed": current_best,
        "evaluated_variant_ids": sorted(evaluated_ids),
        "meaning": (
            "Stop rules apply only inside the current LLM-declared subspace. "
            "A stopped search does not authorize the optimizer to expand the subspace."
        ),
    }


def _variant_id(record: dict[str, Any]) -> str:
    return str(record.get("variant_id") or record.get("design_id") or "")


def _candidate_by_id(valid: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {str(variant["variant_id"]): variant for variant in valid}


def _geometry_score(variant: dict[str, Any]) -> float:
    """Weak geometry prior used only as a tie-breaker before FEM."""
    cells = _cell_set(variant)
    edge_cells = sum(1 for x, y in cells if x in {0, 19} or y in {0, 8})
    corridor_cells = sum(1 for _, y in cells if 3 <= y <= 5)
    interface = 0
    for x, y in cells:
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if not (0 <= nx < 20 and 0 <= ny < 9) or (nx, ny) not in cells:
                interface += 1
    return 0.03 * interface + 0.02 * corridor_cells - 0.20 * edge_cells


def _space_filling_batch(candidates: list[dict[str, Any]], *, count: int) -> list[dict[str, Any]]:
    ranges = _dof_ranges(candidates)
    if len(candidates) <= count:
        return list(candidates)
    selected = [min(candidates, key=lambda item: int(item.get("variant_index", 0)))]
    remaining = [item for item in candidates if item is not selected[0]]
    while remaining and len(selected) < count:
        best = max(
            remaining,
            key=lambda item: (
                min(_combined_distance(item, chosen, ranges) for chosen in selected),
                _geometry_score(item),
                -int(item.get("variant_index", 0)),
            ),
        )
        selected.append(best)
        remaining.remove(best)
    return selected


def _best_evaluated_variant(valid: list[dict[str, Any]], evaluated: list[dict[str, Any]]) -> dict[str, Any] | None:
    by_id = _candidate_by_id(valid)
    scored = [
        item
        for item in evaluated
        if _variant_id(item) in by_id and isinstance(item.get("score"), (int, float))
    ]
    if not scored:
        return None
    best_record = max(scored, key=lambda item: float(item["score"]))
    return by_id[_variant_id(best_record)]


def select_subspace_batch(
    expanded: dict[str, Any],
    *,
    batch_size: int,
    evaluated_records: list[dict[str, Any]] | None = None,
    batch_index: int = 0,
) -> dict[str, Any]:
    """Select the next FEM batch from already compiled valid variants.

    Batch 0 is a space-filling coverage batch. Later batches exclude evaluated
    variants and prioritize neighbors of the current best FEM case while keeping
    diversity guards. If all variants are evaluated, the selection is empty.
    """
    valid = [variant for variant in expanded.get("variants", []) if variant.get("valid")]
    evaluated_records = evaluated_records or []
    evaluated_ids = {_variant_id(item) for item in evaluated_records if _variant_id(item)}
    remaining = [variant for variant in valid if str(variant["variant_id"]) not in evaluated_ids]
    if not remaining:
        return {
            "protocol": "tetris_finite_subspace_batch_optimizer_v1",
            "batch_index": batch_index,
            "batch_size": batch_size,
            "selected_variant_ids": [],
            "selected_variant_indices": [],
            "selection_records": [],
            "evaluated_variant_ids": sorted(evaluated_ids),
            "remaining_valid_count_after_selection": 0,
            "optimizer_note": "All valid variants in the agent-declared subspace have already been evaluated.",
        }

    if batch_index <= 0 or not evaluated_records:
        selected = _space_filling_batch(remaining, count=batch_size)
        roles = ["coverage_anchor"] + ["maximin_coverage"] * (len(selected) - 1)
    else:
        ranges = _dof_ranges(valid)
        best = _best_evaluated_variant(valid, evaluated_records)
        selected = []
        roles = []
        if best is not None:
            nearest = sorted(
                remaining,
                key=lambda item: (
                    _combined_distance(item, best, ranges),
                    -_geometry_score(item),
                    int(item.get("variant_index", 0)),
                ),
            )
            for item in nearest[: max(1, min(2, batch_size))]:
                selected.append(item)
                roles.append("neighbor_of_current_best")
        remaining_pool = [item for item in remaining if item not in selected]
        while remaining_pool and len(selected) < batch_size:
            reference = selected or valid
            best_diverse = max(
                remaining_pool,
                key=lambda item: (
                    min(_combined_distance(item, chosen, ranges) for chosen in reference),
                    _geometry_score(item),
                    -int(item.get("variant_index", 0)),
                ),
            )
            selected.append(best_diverse)
            roles.append("diversity_guard")
            remaining_pool.remove(best_diverse)

    selected = selected[:batch_size]
    selected_ids = [str(variant["variant_id"]) for variant in selected]
    selected_indices = [int(variant["variant_index"]) for variant in selected]
    records = []
    for role, variant in zip(roles, selected):
        records.append(
            {
                "role": role,
                "variant_id": variant["variant_id"],
                "variant_index": variant["variant_index"],
                "dof_state": variant.get("dof_state", {}),
                "geometry_tiebreak_score": _geometry_score(variant),
            }
        )
    return {
        "protocol": "tetris_finite_subspace_batch_optimizer_v1",
        "batch_index": batch_index,
        "batch_size": batch_size,
        "selected_variant_ids": selected_ids,
        "selected_variant_indices": selected_indices,
        "selection_records": records,
        "evaluated_variant_ids": sorted(evaluated_ids),
        "valid_variant_count": len(valid),
        "remaining_valid_count_before_selection": len(remaining),
        "remaining_valid_count_after_selection": max(0, len(remaining) - len(selected)),
        "optimizer_note": (
            "This optimizer only selects among already compiled valid variants in the agent-declared subspace. "
            "It does not create new geometry, mutate blocks, add DOFs, or expand the hypothesis."
        ),
    }
