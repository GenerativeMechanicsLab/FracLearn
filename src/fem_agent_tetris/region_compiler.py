"""Compile region-level Tetris recipes into exact legal tetromino variants."""

from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass
from typing import Any

from .blocks import (
    ALLOWED_ROTATIONS,
    BLOCK_COUNT,
    GRID_NX,
    GRID_NY,
    PHASE2_COUNT,
    blocks_to_label_ascii,
    cells_to_ascii,
    rotated_shape,
)
from .compiler import _validate_variant
from .region_schema import LEGACY_REGION_PATTERN_ALIASES


MAX_CANDIDATES_PER_REGION = 2500
MAX_BACKTRACK_ATTEMPTS = 18000


@dataclass(frozen=True)
class Candidate:
    shape: str
    rotation: int
    anchor: tuple[int, int]
    cells: tuple[tuple[int, int], ...]
    score: float


def _canonical_pattern(pattern: str) -> str:
    canonical = LEGACY_REGION_PATTERN_ALIASES.get(pattern, pattern)
    return LEGACY_REGION_PATTERN_ALIASES.get(canonical, canonical)


def _stable_int(text: str) -> int:
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:12], 16)


def _variant_region_mods(recipe: dict[str, Any], variant_index: int) -> tuple[dict[str, dict[str, int]], dict[str, Any]]:
    mods: dict[str, dict[str, int]] = {}
    state: dict[str, Any] = {}
    radix = 1
    for dof in recipe.get("design_dofs", []):
        values = dof.get("values", [0])
        value = int(values[(variant_index // radix) % len(values)])
        radix *= len(values)
        state[dof["name"]] = {"parameter": dof["parameter"], "value": value, "region_names": dof["region_names"]}
        for region_name in dof.get("region_names", []):
            mods.setdefault(region_name, {})
            mods[region_name][dof["parameter"]] = mods[region_name].get(dof["parameter"], 0) + value
    return mods, state


def _resize_range_around_center(low: int, high: int, *, target_count: int) -> list[int]:
    target_count = max(1, int(target_count))
    center = (low + high) / 2.0
    new_low = int(round(center - (target_count - 1) / 2.0))
    return [new_low, new_low + target_count - 1]


def _shifted_region(region: dict[str, Any], mods: dict[str, int]) -> dict[str, Any]:
    shifted = dict(region)
    x_shift = int(mods.get("x_shift", 0))
    y_shift = int(mods.get("y_shift", 0))
    shifted["x_range"] = [int(region["x_range"][0]) + x_shift, int(region["x_range"][1]) + x_shift]
    shifted["y_range"] = [int(region["y_range"][0]) + y_shift, int(region["y_range"][1]) + y_shift]
    corridor_width = int(mods.get("corridor_width", 0))
    if _canonical_pattern(region["pattern"]) == "empty_cluster" and corridor_width > 0:
        x0, x1 = shifted["x_range"]
        y0, y1 = shifted["y_range"]
        if (y1 - y0) >= (x1 - x0):
            shifted["x_range"] = _resize_range_around_center(x0, x1, target_count=corridor_width)
        else:
            shifted["y_range"] = _resize_range_around_center(y0, y1, target_count=corridor_width)
    shifted["compiler_knobs"] = {
        "stagger": int(mods.get("stagger", 0)),
        "corridor_width": corridor_width,
        "density_bias": int(mods.get("density_bias", 0)),
    }
    return shifted


def _region_bounds_valid(region: dict[str, Any]) -> bool:
    x0, x1 = region["x_range"]
    y0, y1 = region["y_range"]
    return 0 <= x0 <= x1 < GRID_NX and 0 <= y0 <= y1 < GRID_NY


def _centroid(cells: tuple[tuple[int, int], ...]) -> tuple[float, float]:
    return sum(x for x, _ in cells) / len(cells), sum(y for _, y in cells) / len(cells)


def _normalized_position(region: dict[str, Any], cells: tuple[tuple[int, int], ...]) -> tuple[float, float]:
    x0, x1 = region["x_range"]
    y0, y1 = region["y_range"]
    cx, cy = _centroid(cells)
    width = max(1.0, float(x1 - x0))
    height = max(1.0, float(y1 - y0))
    return (cx - x0) / width, (cy - y0) / height


def _orientation_penalty(candidate: Candidate, *, preferred: str) -> float:
    xs = [x for x, _ in candidate.cells]
    ys = [y for _, y in candidate.cells]
    block_width = max(xs) - min(xs) + 1
    block_height = max(ys) - min(ys) + 1
    if preferred == "horizontal":
        return 0.0 if block_width >= block_height else 0.25
    if preferred == "vertical":
        return 0.0 if block_height >= block_width else 0.25
    return 0.0


def _distance_to_center(u: float, v: float) -> float:
    return ((u - 0.5) ** 2 + (v - 0.5) ** 2) ** 0.5


def _pattern_score(region: dict[str, Any], candidate: Candidate) -> float:
    x0, x1 = region["x_range"]
    y0, y1 = region["y_range"]
    u, v = _normalized_position(region, candidate.cells)
    width = max(1, x1 - x0 + 1)
    height = max(1, y1 - y0 + 1)
    knobs = region.get("compiler_knobs", {})
    stagger = int(knobs.get("stagger", 0))
    corridor_width = int(knobs.get("corridor_width", 0))
    pattern = _canonical_pattern(region["pattern"])
    if pattern == "compact_cluster":
        return _distance_to_center(u, v)
    if pattern == "empty_cluster":
        return 0.0
    if pattern == "fragmented_cloud":
        return 0.2 * _distance_to_center(u, v)
    if pattern == "horizontal_band":
        return abs(v - 0.5) + _orientation_penalty(candidate, preferred="horizontal")
    if pattern == "vertical_band":
        return abs(u - 0.5) + _orientation_penalty(candidate, preferred="vertical")
    if pattern == "horizontal_stagger":
        levels = max(2, min(6, height))
        lane_index = int(max(0, min(levels - 1, (v * levels)))) + stagger
        target_u = 0.35 if lane_index % 2 == 0 else 0.65
        return abs(u - target_u) + 0.15 * abs(v - 0.5) + _orientation_penalty(candidate, preferred="horizontal")
    if pattern == "vertical_stagger":
        levels = max(2, min(6, width))
        lane_index = int(max(0, min(levels - 1, (u * levels)))) + stagger
        target_v = 0.35 if lane_index % 2 == 0 else 0.65
        return abs(v - target_v) + 0.15 * abs(u - 0.5) + _orientation_penalty(candidate, preferred="vertical")
    if pattern == "two_lane_horizontal":
        separation = min(0.25, 0.16 + 0.02 * max(0, corridor_width))
        return min(abs(v - (0.5 - separation)), abs(v - (0.5 + separation))) + _orientation_penalty(
            candidate, preferred="horizontal"
        )
    if pattern == "two_lane_vertical":
        separation = min(0.25, 0.16 + 0.02 * max(0, corridor_width))
        return min(abs(u - (0.5 - separation)), abs(u - (0.5 + separation))) + _orientation_penalty(
            candidate, preferred="vertical"
        )
    if pattern == "diagonal_chain":
        if stagger < 0:
            return abs(v - (1.0 - u))
        return abs(v - u)
    return _distance_to_center(u, v)


def _candidate_spacing_score(candidate: Candidate, chosen: list[Candidate]) -> float:
    if not chosen:
        return candidate.score
    cx, cy = _centroid(candidate.cells)
    nearest = min(((cx - ox) ** 2 + (cy - oy) ** 2) ** 0.5 for ox, oy in (_centroid(item.cells) for item in chosen))
    return candidate.score - nearest


def _candidate_placements(region: dict[str, Any], *, seed: int, variant_index: int) -> list[Candidate]:
    rng = random.Random(seed + variant_index * 1009 + _stable_int(str(region["name"])))
    x0, x1 = region["x_range"]
    y0, y1 = region["y_range"]
    candidates: list[Candidate] = []
    for shape in region["allowed_shapes"]:
        for rotation in ALLOWED_ROTATIONS:
            local = rotated_shape(shape, rotation)
            max_dx = max(x for x, _ in local)
            max_dy = max(y for _, y in local)
            for ax in range(x0, x1 - max_dx + 1):
                for ay in range(y0, y1 - max_dy + 1):
                    cells = tuple((ax + x, ay + y) for x, y in local)
                    if all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in cells):
                        dummy = Candidate(shape=shape, rotation=rotation, anchor=(ax, ay), cells=cells, score=0.0)
                        score = _pattern_score(region, dummy) + rng.random() * 0.12
                        candidates.append(Candidate(shape=shape, rotation=rotation, anchor=(ax, ay), cells=cells, score=score))
    candidates.sort(key=lambda item: (item.score, item.shape, item.rotation, item.anchor))
    return candidates[:MAX_CANDIDATES_PER_REGION]


def _region_area(region: dict[str, Any]) -> int:
    x0, x1 = region["x_range"]
    y0, y1 = region["y_range"]
    return max(0, x1 - x0 + 1) * max(0, y1 - y0 + 1)


def _placement_priority(
    *,
    region_index: int,
    region: dict[str, Any],
    shifted: dict[str, Any],
    candidates: list[Candidate],
) -> tuple[float, float, int, int, int]:
    """Prioritize constrained regions before broad filler regions.

    This is a harness-faithfulness rule, not an optimizer. It protects small
    agent-declared context/secondary regions from being consumed by a large
    primary region placed earlier in recipe order.
    """

    budget = max(1, int(region["block_budget"]))
    area = _region_area(shifted)
    candidate_count = len(candidates)
    slack = candidate_count / budget
    return (slack, float(area), budget, candidate_count, region_index)


def _placement_priority_record(priority: tuple[float, float, int, int, int]) -> dict[str, Any]:
    return {
        "candidate_slack_per_requested_block": priority[0],
        "region_area": int(priority[1]),
        "requested_blocks": priority[2],
        "candidate_count": priority[3],
        "recipe_region_index": priority[4],
    }


def _select_region_candidates(
    candidates: list[Candidate],
    *,
    pattern: str,
    block_budget: int,
    occupied: set[tuple[int, int]],
    forbidden: set[tuple[int, int]],
) -> tuple[list[Candidate], dict[str, Any]]:
    attempts = 0
    best_count = 0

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

    def acceptable(candidate: Candidate, used: set[tuple[int, int]]) -> bool:
        cell_set = set(candidate.cells)
        if cell_set & forbidden or cell_set & occupied or cell_set & used:
            return False
        # Keep region compilation from accidentally creating the continuous-wall
        # artifact that the agent was explicitly asked to avoid.
        return longest_row_run(occupied | used | cell_set) < 10

    def backtrack(start: int, chosen: list[Candidate], used: set[tuple[int, int]]) -> list[Candidate] | None:
        nonlocal attempts, best_count
        attempts += 1
        best_count = max(best_count, len(chosen))
        if attempts > MAX_BACKTRACK_ATTEMPTS:
            return None
        if len(chosen) == block_budget:
            return list(chosen)
        remaining_needed = block_budget - len(chosen)
        if len(candidates) - start < remaining_needed:
            return None
        for idx in range(start, len(candidates)):
            candidate = candidates[idx]
            if not acceptable(candidate, used):
                continue
            cell_set = set(candidate.cells)
            chosen.append(candidate)
            result = backtrack(idx + 1, chosen, used | cell_set)
            if result is not None:
                return result
            chosen.pop()
        return None

    selected: list[Candidate] | None = None
    if _canonical_pattern(pattern) == "fragmented_cloud":
        greedy: list[Candidate] = []
        used: set[tuple[int, int]] = set()
        while len(greedy) < block_budget:
            valid_candidates = [candidate for candidate in candidates if acceptable(candidate, used)]
            if not valid_candidates:
                break
            candidate = min(valid_candidates, key=lambda item: (_candidate_spacing_score(item, greedy), item.shape, item.rotation, item.anchor))
            greedy.append(candidate)
            used.update(candidate.cells)
        selected = greedy if len(greedy) == block_budget else None
        best_count = max(best_count, len(greedy))
    if selected is None:
        selected = backtrack(0, [], set())
    if selected is None:
        greedy: list[Candidate] = []
        used: set[tuple[int, int]] = set()
        for candidate in candidates:
            if acceptable(candidate, used):
                greedy.append(candidate)
                used.update(candidate.cells)
                if len(greedy) == block_budget:
                    selected = greedy
                    break
    diagnostics = {
        "candidate_count": len(candidates),
        "requested_blocks": block_budget,
        "selected_blocks": len(selected or []),
        "search_attempts": attempts,
        "best_partial_count": best_count,
        "attempt_limit": MAX_BACKTRACK_ATTEMPTS,
    }
    return selected or [], diagnostics


def compile_region_family(recipe: dict[str, Any], *, n_variants: int, seed: int = 17) -> dict[str, Any]:
    """Compile region recipe variants into the same low-level variant format as exact-anchor recipes."""
    variants: list[dict[str, Any]] = []
    for variant_index in range(n_variants):
        region_mods, dof_state = _variant_region_mods(recipe, variant_index)
        forbidden: set[tuple[int, int]] = set()
        empty_region_diagnostics: list[dict[str, Any]] = []
        base_compile_errors: list[str] = []
        shifted_regions: list[tuple[int, dict[str, Any], dict[str, Any] | None]] = []
        for region_index, region in enumerate(recipe["regions"]):
            shifted = _shifted_region(region, region_mods.get(region["name"], {}))
            if not _region_bounds_valid(shifted):
                base_compile_errors.append(f"region {region['name']} shifted out of grid: x={shifted['x_range']} y={shifted['y_range']}")
                empty_region_diagnostics.append({"region": region["name"], "error": "region_out_of_bounds", "shifted_region": shifted})
                shifted_regions.append((region_index, region, None))
            else:
                shifted_regions.append((region_index, region, shifted))

        for _region_index, region, shifted in shifted_regions:
            if shifted is None:
                continue
            if _canonical_pattern(shifted["pattern"]) == "empty_cluster":
                x0, x1 = shifted["x_range"]
                y0, y1 = shifted["y_range"]
                forbidden_cells = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
                forbidden.update(forbidden_cells)
                empty_region_diagnostics.append(
                    {
                        "region": region["name"],
                        "pattern": region["pattern"],
                        "canonical_pattern": "empty_cluster",
                        "shifted_x_range": shifted["x_range"],
                        "shifted_y_range": shifted["y_range"],
                        "candidate_count": 0,
                        "requested_blocks": 0,
                        "selected_blocks": 0,
                        "forbidden_cell_count": len(forbidden_cells),
                    }
                )
                continue

        material_entries: list[tuple[tuple[float, float, int, int, int], int, dict[str, Any], dict[str, Any], list[Candidate]]] = []
        for region_index, region, shifted in shifted_regions:
            if shifted is None or _canonical_pattern(shifted["pattern"]) == "empty_cluster":
                continue
            candidates = _candidate_placements(shifted, seed=seed, variant_index=variant_index)
            priority = _placement_priority(region_index=region_index, region=region, shifted=shifted, candidates=candidates)
            material_entries.append((priority, region_index, region, shifted, candidates))

        def attempt_order(
            ordered_entries: list[tuple[tuple[float, float, int, int, int], int, dict[str, Any], dict[str, Any], list[Candidate]]],
            *,
            order_name: str,
        ) -> dict[str, Any]:
            occupied: set[tuple[int, int]] = set()
            compiled_blocks: list[dict[str, Any]] = []
            placement_diagnostics: list[dict[str, Any]] = list(empty_region_diagnostics)
            compile_errors: list[str] = list(base_compile_errors)
            for placement_order, (_priority, region_index, region, shifted, candidates) in enumerate(ordered_entries):
                selected, diagnostics = _select_region_candidates(
                    candidates,
                    pattern=shifted["pattern"],
                    block_budget=int(region["block_budget"]),
                    occupied=occupied,
                    forbidden=forbidden,
                )
                diagnostics.update(
                    {
                        "region": region["name"],
                        "placement_order": placement_order,
                        "placement_order_strategy": order_name,
                        "placement_priority": _placement_priority_record(_priority),
                        "recipe_region_index": region_index,
                        "pattern": region["pattern"],
                        "canonical_pattern": _canonical_pattern(region["pattern"]),
                        "shifted_x_range": shifted["x_range"],
                        "shifted_y_range": shifted["y_range"],
                    }
                )
                placement_diagnostics.append(diagnostics)
                if len(selected) != int(region["block_budget"]):
                    compile_errors.append(
                        f"region {region['name']} could place only {len(selected)}/{region['block_budget']} requested blocks"
                    )
                for local_index, candidate in enumerate(selected):
                    block_id = f"R{region_index:02d}B{local_index:02d}"
                    block = {
                        "block_id": block_id,
                        "shape": candidate.shape,
                        "rotation": candidate.rotation,
                        "anchor": [candidate.anchor[0], candidate.anchor[1]],
                        "role": region["purpose"],
                        "region_name": region["name"],
                        "region_pattern": region["pattern"],
                        "canonical_region_pattern": _canonical_pattern(region["pattern"]),
                        "cells": [[x, y] for x, y in candidate.cells],
                        "applied_translation": {"dx": 0, "dy": 0},
                    }
                    compiled_blocks.append(block)
                    occupied.update(candidate.cells)
            errors, validation_diagnostics = _validate_variant(compiled_blocks, occupied)
            errors = sorted(set(errors + compile_errors))
            missing_blocks = sum(
                max(0, int(item.get("requested_blocks") or 0) - int(item.get("selected_blocks") or 0))
                for item in placement_diagnostics
                if isinstance(item, dict)
            )
            return {
                "order_name": order_name,
                "compiled_blocks": compiled_blocks,
                "occupied": occupied,
                "placement_diagnostics": placement_diagnostics,
                "errors": errors,
                "validation_diagnostics": validation_diagnostics,
                "placed_blocks": len(compiled_blocks),
                "missing_blocks": missing_blocks,
            }

        order_attempts: list[dict[str, Any]] = []
        if material_entries:
            constrained_first = sorted(material_entries, key=lambda item: item[0])
            order_attempts.append(attempt_order(constrained_first, order_name="constrained_first"))
            if order_attempts[-1]["errors"]:
                recipe_order = sorted(material_entries, key=lambda item: item[1])
                if [item[1] for item in recipe_order] != [item[1] for item in constrained_first]:
                    order_attempts.append(attempt_order(recipe_order, order_name="recipe_order_fallback"))
        else:
            order_attempts.append(attempt_order([], order_name="no_material_regions"))
        chosen_attempt = min(
            enumerate(order_attempts),
            key=lambda pair: (
                1 if pair[1]["errors"] else 0,
                pair[1]["missing_blocks"],
                -pair[1]["placed_blocks"],
                pair[0],
            ),
        )[1]
        compiled_blocks = chosen_attempt["compiled_blocks"]
        occupied = chosen_attempt["occupied"]
        errors = chosen_attempt["errors"]
        validation_diagnostics = chosen_attempt["validation_diagnostics"]
        validation_diagnostics["valid"] = not errors
        validation_diagnostics["placement_order_strategy"] = chosen_attempt["order_name"]
        validation_diagnostics["placement_order_attempts"] = [
            {
                "order_name": attempt["order_name"],
                "valid": not attempt["errors"],
                "placed_blocks": attempt["placed_blocks"],
                "missing_blocks": attempt["missing_blocks"],
                "error_count": len(attempt["errors"]),
            }
            for attempt in order_attempts
        ]
        validation_diagnostics["placement_diagnostics"] = chosen_attempt["placement_diagnostics"]
        validation_diagnostics["region_allocation"] = [
            {
                "region": region["name"],
                "requested_blocks": region["block_budget"],
                "placed_blocks": sum(1 for block in compiled_blocks if block.get("region_name") == region["name"]),
                "pattern": region["pattern"],
                "canonical_pattern": _canonical_pattern(region["pattern"]),
            }
            for region in recipe["regions"]
        ]
        variant_id = f"{recipe['family_name']}_v{variant_index:03d}"
        variants.append(
            {
                "variant_id": variant_id,
                "variant_index": variant_index,
                "valid": not errors,
                "validation_errors": errors,
                "validation_diagnostics": validation_diagnostics,
                "dof_state": dof_state,
                "blocks": compiled_blocks,
                "phase2_cells": [[x, y] for x, y in sorted(occupied)],
                "design_ascii_preview": cells_to_ascii(occupied),
                "block_label_ascii_preview": blocks_to_label_ascii(compiled_blocks),
                "region_allocation": validation_diagnostics["region_allocation"],
            }
        )
    valid_count = sum(1 for variant in variants if variant["valid"])
    return {
        "protocol": "tetris_region_recipe_v1",
        "grid": {"nx": GRID_NX, "ny": GRID_NY, "phase2_count": PHASE2_COUNT, "block_count": BLOCK_COUNT},
        "family_name": recipe["family_name"],
        "variants": variants,
        "family_metrics": {
            "variant_count": len(variants),
            "valid_variant_count": valid_count,
            "validity_rate": valid_count / len(variants) if variants else 0.0,
        },
    }
