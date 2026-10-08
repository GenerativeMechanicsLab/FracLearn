"""Deterministic geometry-only feedback for the Tetris-52 protocol."""

from __future__ import annotations

from collections import Counter, deque
from typing import Any

from .blocks import GRID_NX, GRID_NY


def _cell_set(variant: dict[str, Any]) -> set[tuple[int, int]]:
    return {(int(x), int(y)) for x, y in variant.get("phase2_cells", [])}


def _neighbors(x: int, y: int) -> list[tuple[int, int]]:
    return [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]


def cluster_count(cells: set[tuple[int, int]]) -> int:
    remaining = set(cells)
    count = 0
    while remaining:
        count += 1
        start = remaining.pop()
        queue: deque[tuple[int, int]] = deque([start])
        while queue:
            x, y = queue.popleft()
            for nbr in _neighbors(x, y):
                if nbr in remaining:
                    remaining.remove(nbr)
                    queue.append(nbr)
    return count


def interface_edges(cells: set[tuple[int, int]]) -> int:
    edges = 0
    for x, y in cells:
        for nx, ny in _neighbors(x, y):
            if not (0 <= nx < GRID_NX and 0 <= ny < GRID_NY) or (nx, ny) not in cells:
                edges += 1
    return edges


def longest_row_run(cells: set[tuple[int, int]]) -> int:
    longest = 0
    for y in range(GRID_NY):
        run = 0
        for x in range(GRID_NX):
            if (x, y) in cells:
                run += 1
                longest = max(longest, run)
            else:
                run = 0
    return longest


def hamming_distance(a: set[tuple[int, int]], b: set[tuple[int, int]]) -> int:
    return len(a.symmetric_difference(b))


def variant_geometry_metrics(variant: dict[str, Any]) -> dict[str, Any]:
    cells = _cell_set(variant)
    shapes = Counter(str(block.get("shape")) for block in variant.get("blocks", []))
    edge_cells = sum(1 for x, y in cells if x in {0, GRID_NX - 1} or y in {0, GRID_NY - 1})
    centerline = sum(1 for x, y in cells if y == 4)
    corridor = sum(1 for x, y in cells if 3 <= y <= 5)
    longest = longest_row_run(cells)
    return {
        "variant_id": variant["variant_id"],
        "valid": variant["valid"],
        "block_usage": dict(sorted(shapes.items())),
        "phase2_cluster_count_4nbr": cluster_count(cells),
        "interface_edges_4nbr": interface_edges(cells),
        "edge_phase2_count": edge_cells,
        "edge_contact_warning": edge_cells > 0,
        "centerline_phase2_count": centerline,
        "corridor_y3_to_y5_phase2_count": corridor,
        "longest_horizontal_phase2_run": longest,
        "continuous_wall_warning": longest >= 10,
        "validation_errors": variant.get("validation_errors", []),
    }


def add_diversity_metrics(variants: list[dict[str, Any]], metrics: list[dict[str, Any]]) -> None:
    cell_sets = [_cell_set(variant) for variant in variants]
    all_distances: list[int] = []
    for index, metric in enumerate(metrics):
        distances = [hamming_distance(cell_sets[index], other) for j, other in enumerate(cell_sets) if j != index]
        all_distances.extend(distances)
        metric["min_hamming_to_other"] = min(distances) if distances else 0
        metric["mean_hamming_to_other"] = sum(distances) / len(distances) if distances else 0.0
    if metrics:
        metrics[0]["_family_pairwise_distances"] = all_distances


def invalid_variant_diagnostics(variants: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate invalid compile diagnostics into agent-actionable feedback."""
    invalid = [variant for variant in variants if not variant.get("valid", False)]
    overlap_pairs: Counter[str] = Counter()
    out_of_bounds_blocks: Counter[str] = Counter()
    dof_value_failures: Counter[str] = Counter()
    region_placement_failures: Counter[str] = Counter()
    region_partial_counts: dict[str, list[int]] = {}
    region_candidate_slack: dict[str, list[float]] = {}
    invalid_entries: list[dict[str, Any]] = []
    for variant in invalid:
        diagnostics = variant.get("validation_diagnostics", {})
        overlaps = diagnostics.get("overlaps", []) if isinstance(diagnostics, dict) else []
        out_of_bounds = diagnostics.get("out_of_bounds_cells", []) if isinstance(diagnostics, dict) else []
        placement_diagnostics = diagnostics.get("placement_diagnostics", []) if isinstance(diagnostics, dict) else []
        for item in overlaps:
            a = str(item.get("block_a", "?"))
            b = str(item.get("block_b", "?"))
            pair = "--".join(sorted([a, b]))
            overlap_pairs[pair] += 1
        for item in out_of_bounds:
            out_of_bounds_blocks[str(item.get("block_id", "?"))] += 1
        for dof_name, value in variant.get("dof_state", {}).items():
            if isinstance(value, dict):
                if "dx" in value or "dy" in value:
                    key = f"{dof_name}:dx={value.get('dx')},dy={value.get('dy')}"
                elif "parameter" in value and "value" in value:
                    key = f"{dof_name}:{value.get('parameter')}={value.get('value')}"
                else:
                    key = f"{dof_name}:{value}"
            else:
                key = f"{dof_name}:{value}"
            dof_value_failures[key] += 1
        compact_placement: list[dict[str, Any]] = []
        for item in placement_diagnostics:
            if not isinstance(item, dict):
                continue
            region = str(item.get("region", "?"))
            requested = int(item.get("requested_blocks") or 0)
            selected = int(item.get("selected_blocks") or 0)
            best_partial = int(item.get("best_partial_count") or selected)
            priority = item.get("placement_priority", {})
            slack = priority.get("candidate_slack_per_requested_block") if isinstance(priority, dict) else None
            if requested and selected < requested:
                region_placement_failures[region] += 1
                region_partial_counts.setdefault(region, []).append(best_partial)
                if isinstance(slack, (int, float)):
                    region_candidate_slack.setdefault(region, []).append(float(slack))
            compact_placement.append(
                {
                    "region": region,
                    "pattern": item.get("pattern"),
                    "placement_order": item.get("placement_order"),
                    "requested_blocks": requested,
                    "selected_blocks": selected,
                    "best_partial_count": best_partial,
                    "candidate_count": item.get("candidate_count"),
                    "candidate_slack_per_requested_block": slack,
                }
            )
        invalid_entries.append(
            {
                "variant_id": variant["variant_id"],
                "dof_state": variant.get("dof_state", {}),
                "validation_errors": variant.get("validation_errors", []),
                "overlaps": overlaps,
                "out_of_bounds_cells": out_of_bounds,
                "placement_diagnostics": compact_placement,
                "phase2_count": diagnostics.get("phase2_count") if isinstance(diagnostics, dict) else None,
            }
        )
    region_summary = []
    for region, count in region_placement_failures.most_common():
        partials = region_partial_counts.get(region, [])
        slacks = region_candidate_slack.get(region, [])
        region_summary.append(
            {
                "region": region,
                "failed_variant_count": count,
                "best_partial_min": min(partials) if partials else None,
                "best_partial_max": max(partials) if partials else None,
                "mean_candidate_slack_per_requested_block": sum(slacks) / len(slacks) if slacks else None,
            }
        )
    return {
        "invalid_variant_count": len(invalid),
        "invalid_variants": invalid_entries,
        "recurring_overlap_pairs": dict(overlap_pairs.most_common()),
        "recurring_out_of_bounds_blocks": dict(out_of_bounds_blocks.most_common()),
        "dof_value_failure_counts": dict(dof_value_failures.most_common()),
        "region_placement_failure_counts": dict(region_placement_failures.most_common()),
        "region_placement_failure_summary": region_summary,
        "agent_action_hint": (
            "Use these diagnostics to narrow or shift DOF values, separate recurring overlap pairs, "
            "move edge-touching blocks inward, broaden low-slack regions, or rebalance block budgets away "
            "from regions that repeatedly place only a partial budget. The harness did not repair these designs."
        ),
    }


def harness_assessment(*, validity_rate: float, edge_warning_count: int, wall_warning_count: int, invalid_count: int) -> dict[str, Any]:
    reasons: list[str] = []
    if validity_rate < 0.8:
        reasons.append(f"validity_rate {validity_rate:.3f} is below the 0.800 agent-only readiness threshold")
    if wall_warning_count:
        reasons.append(f"{wall_warning_count} valid variants have continuous-wall warnings")
    if edge_warning_count:
        reasons.append(f"{edge_warning_count} valid variants touch specimen edges")
    if invalid_count:
        reasons.append(f"{invalid_count} variants failed deterministic compilation")
    if validity_rate < 0.8 or wall_warning_count:
        status = "needs_agent_revision"
    elif edge_warning_count or invalid_count:
        status = "usable_with_warnings"
    else:
        status = "ready_for_next_stage"
    return {
        "status": status,
        "readiness_threshold": 0.8,
        "reasons": reasons,
        "meaning": (
            "This is a harness-level readiness label for agent debugging only. "
            "It is not a FEM performance score."
        ),
    }


def build_geometry_mock_feedback(recipe: dict[str, Any], expanded: dict[str, Any], *, selected_ids: list[str]) -> dict[str, Any]:
    variants = expanded["variants"]
    metrics = [variant_geometry_metrics(variant) for variant in variants]
    add_diversity_metrics(variants, metrics)
    valid = [metric for metric in metrics if metric["valid"]]
    pairwise = metrics[0].pop("_family_pairwise_distances", []) if metrics else []
    invalid_diagnostics = invalid_variant_diagnostics(variants)
    family = {
        "validity_rate": expanded["family_metrics"]["validity_rate"],
        "valid_variant_count": expanded["family_metrics"]["valid_variant_count"],
        "variant_count": expanded["family_metrics"]["variant_count"],
        "mean_interface_edges_4nbr": sum(v["interface_edges_4nbr"] for v in valid) / len(valid) if valid else 0.0,
        "mean_cluster_count_4nbr": sum(v["phase2_cluster_count_4nbr"] for v in valid) / len(valid) if valid else 0.0,
        "min_pairwise_hamming": min(pairwise) if pairwise else 0,
        "max_pairwise_hamming": max(pairwise) if pairwise else 0,
        "mean_pairwise_hamming": sum(pairwise) / len(pairwise) if pairwise else 0.0,
        "edge_warning_count": sum(1 for v in valid if v["edge_contact_warning"]),
        "wall_warning_count": sum(1 for v in valid if v["continuous_wall_warning"]),
    }
    family["harness_assessment"] = harness_assessment(
        validity_rate=family["validity_rate"],
        edge_warning_count=family["edge_warning_count"],
        wall_warning_count=family["wall_warning_count"],
        invalid_count=invalid_diagnostics["invalid_variant_count"],
    )
    return {
        "protocol": "tetris_geometry_feedback_v1",
        "evidence_type": "geometry_proxy_not_FEM",
        "warning": "This feedback is deterministic pre-FEM geometry evidence only. It must not be interpreted as fracture performance.",
        "family_name": recipe["family_name"],
        "mechanistic_hypothesis": recipe["mechanistic_hypothesis"],
        "selected_variant_ids": selected_ids,
        "family_metrics": family,
        "variant_metrics": metrics,
        "invalid_variant_diagnostics": invalid_diagnostics,
        "mechanism_preservation_checks": [
            {
                "check": "all_selected_variants_valid",
                "passed": all(next((m for m in metrics if m["variant_id"] == vid), {}).get("valid", False) for vid in selected_ids),
            },
            {
                "check": "design_subspace_or_regions_not_empty",
                "passed": bool(recipe.get("design_subspace")) or bool(recipe.get("regions")),
            },
            {
                "check": "design_dofs_available",
                "passed": bool(recipe.get("design_dofs")),
            },
        ],
    }


def select_variants(expanded: dict[str, Any], *, select_count: int) -> list[dict[str, Any]]:
    """Select valid representatives using simple max-min Hamming diversity."""
    valid = [variant for variant in expanded["variants"] if variant["valid"]]
    if not valid:
        return []
    selected = [valid[0]]
    remaining = valid[1:]
    while remaining and len(selected) < select_count:
        selected_sets = [_cell_set(item) for item in selected]
        best = max(
            remaining,
            key=lambda item: min(hamming_distance(_cell_set(item), selected_set) for selected_set in selected_sets),
        )
        selected.append(best)
        remaining.remove(best)
    return selected
