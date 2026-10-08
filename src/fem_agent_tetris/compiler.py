"""Compiler from agent Tetris recipes to concrete 20 x 9 phase maps."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from .blocks import BLOCK_COUNT, GRID_NX, GRID_NY, PHASE2_COUNT, blocks_to_label_ascii, cells_to_ascii, placement_cells


def _variant_translation_map(recipe: dict[str, Any], variant_index: int) -> tuple[dict[str, tuple[int, int]], dict[str, Any]]:
    translations: dict[str, tuple[int, int]] = {}
    dof_state: dict[str, Any] = {}
    radix = 1
    for dof in recipe.get("design_dofs", []):
        values = dof.get("values", [{"dx": 0, "dy": 0}])
        value = values[(variant_index // radix) % len(values)]
        radix *= len(values)
        dof_state[dof["name"]] = value
        for block_id in dof.get("block_ids", []):
            dx0, dy0 = translations.get(block_id, (0, 0))
            translations[block_id] = (dx0 + int(value["dx"]), dy0 + int(value["dy"]))
    return translations, dof_state


def _validate_variant(blocks: list[dict[str, Any]], phase2: set[tuple[int, int]]) -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    diagnostics: dict[str, Any] = {
        "block_count": len(blocks),
        "phase2_count": len(phase2),
        "expected_block_count": BLOCK_COUNT,
        "expected_phase2_count": PHASE2_COUNT,
        "overlaps": [],
        "out_of_bounds_cells": [],
        "short_blocks": [],
    }
    if len(blocks) != BLOCK_COUNT:
        errors.append(f"variant must contain exactly {BLOCK_COUNT} blocks")
    seen: dict[tuple[int, int], str] = {}
    for block in blocks:
        cells = block.get("cells", [])
        if len(cells) != 4:
            errors.append(f"{block.get('block_id', '?')} does not occupy exactly 4 cells")
            diagnostics["short_blocks"].append({"block_id": block.get("block_id", "?"), "cell_count": len(cells)})
        for x, y in cells:
            coord = (int(x), int(y))
            if not (0 <= coord[0] < GRID_NX and 0 <= coord[1] < GRID_NY):
                errors.append(f"{block.get('block_id', '?')} out of bounds at {coord}")
                diagnostics["out_of_bounds_cells"].append({"block_id": block.get("block_id", "?"), "cell": [coord[0], coord[1]]})
            if coord in seen:
                errors.append(f"{block.get('block_id', '?')} overlaps {seen[coord]} at {coord}")
                diagnostics["overlaps"].append(
                    {
                        "block_a": seen[coord],
                        "block_b": block.get("block_id", "?"),
                        "cell": [coord[0], coord[1]],
                    }
                )
            seen[coord] = str(block.get("block_id", "?"))
    if len(phase2) != PHASE2_COUNT:
        errors.append(f"phase-2 cell count must be {PHASE2_COUNT}, got {len(phase2)}")
    diagnostics["valid"] = not errors
    return sorted(set(errors)), diagnostics


def compile_tetris_family(recipe: dict[str, Any], *, n_variants: int) -> dict[str, Any]:
    """Compile a recipe into concrete variants without inventing geometry."""
    variants: list[dict[str, Any]] = []
    for variant_index in range(n_variants):
        translations, dof_state = _variant_translation_map(recipe, variant_index)
        compiled_blocks: list[dict[str, Any]] = []
        phase2: set[tuple[int, int]] = set()
        for block in recipe["tetris_blocks"]:
            block_copy = deepcopy(block)
            dx, dy = translations.get(block["block_id"], (0, 0))
            cells = placement_cells(block, dx=dx, dy=dy)
            block_copy["applied_translation"] = {"dx": dx, "dy": dy}
            block_copy["cells"] = cells
            compiled_blocks.append(block_copy)
            phase2.update((int(x), int(y)) for x, y in cells)
        errors, diagnostics = _validate_variant(compiled_blocks, phase2)
        variant_id = f"{recipe['family_name']}_v{variant_index:03d}"
        variants.append(
            {
                "variant_id": variant_id,
                "variant_index": variant_index,
                "valid": not errors,
                "validation_errors": errors,
                "validation_diagnostics": diagnostics,
                "dof_state": dof_state,
                "blocks": compiled_blocks,
                "phase2_cells": [[x, y] for x, y in sorted(phase2)],
                "design_ascii_preview": cells_to_ascii(phase2),
                "block_label_ascii_preview": blocks_to_label_ascii(compiled_blocks),
            }
        )
    valid_count = sum(1 for variant in variants if variant["valid"])
    return {
        "protocol": "tetris_mechanism_v1",
        "grid": {"nx": GRID_NX, "ny": GRID_NY, "phase2_count": PHASE2_COUNT, "block_count": BLOCK_COUNT},
        "family_name": recipe["family_name"],
        "variants": variants,
        "family_metrics": {
            "variant_count": len(variants),
            "valid_variant_count": valid_count,
            "validity_rate": valid_count / len(variants) if variants else 0.0,
        },
    }
