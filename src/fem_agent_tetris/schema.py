"""Schema and validation helpers for the Tetris-52 protocol."""

from __future__ import annotations

from typing import Any

from .blocks import ALLOWED_ROTATIONS, ALLOWED_SHAPES, BLOCK_COUNT


TETRIS_RECIPE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "family_name",
        "mechanistic_hypothesis",
        "design_principles",
        "design_subspace",
        "tetris_blocks",
        "design_dofs",
        "variant_generation_plan",
        "expected_observations",
        "falsification_rule",
    ],
    "properties": {
        "family_name": {"type": "string"},
        "mechanistic_hypothesis": {"type": "string"},
        "design_principles": {"type": "array", "items": {"type": "string"}},
        "design_subspace": {"type": "object"},
        "tetris_blocks": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["block_id", "shape", "rotation", "anchor", "role"],
                "properties": {
                    "block_id": {"type": "string"},
                    "shape": {"type": "string", "enum": list(ALLOWED_SHAPES)},
                    "rotation": {"type": "integer", "enum": list(ALLOWED_ROTATIONS)},
                    "anchor": {
                        "type": "array",
                        "minItems": 2,
                        "maxItems": 2,
                        "items": {"type": "integer"},
                    },
                    "role": {"type": "string"},
                    "dof_links": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "design_dofs": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "parameter", "block_ids", "values", "purpose"],
                "properties": {
                    "name": {"type": "string"},
                    "parameter": {"type": "string", "enum": ["translate_blocks"]},
                    "block_ids": {"type": "array", "items": {"type": "string"}},
                    "values": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": ["dx", "dy"],
                            "properties": {"dx": {"type": "integer"}, "dy": {"type": "integer"}},
                        },
                    },
                    "purpose": {"type": "string"},
                },
            },
        },
        "variant_generation_plan": {"type": "object"},
        "expected_observations": {"type": "array", "items": {"type": "string"}},
        "falsification_rule": {"type": "string"},
    },
}


TETRIS_REFLECTION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "reflection_summary",
        "evidence_used",
        "hypothesis_status",
        "what_geometry_supported",
        "what_geometry_failed",
        "next_round_updates",
        "avoid_next_round",
        "harness_issues",
    ],
    "properties": {
        "reflection_summary": {"type": "string"},
        "evidence_used": {"type": "array", "items": {"type": "string"}},
        "hypothesis_status": {
            "type": "string",
            "enum": ["supported", "partially_supported", "not_supported", "unclear"],
        },
        "what_geometry_supported": {"type": "array", "items": {"type": "string"}},
        "what_geometry_failed": {"type": "array", "items": {"type": "string"}},
        "next_round_updates": {"type": "array", "items": {"type": "string"}},
        "avoid_next_round": {"type": "array", "items": {"type": "string"}},
        "harness_issues": {"type": "array", "items": {"type": "string"}},
    },
}


TETRIS_FEM_REFLECTION_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "reflection_summary",
        "evidence_used",
        "evidence_table",
        "champion_comparison",
        "hypothesis_status",
        "what_fem_supported",
        "what_fem_failed",
        "hypothesis_ledger_updates",
        "next_design_experiment",
        "next_round_updates",
        "avoid_next_round",
        "harness_issues",
    ],
    "properties": {
        "reflection_summary": {"type": "string"},
        "evidence_used": {"type": "array", "items": {"type": "string"}},
        "evidence_table": {"type": "array", "items": {"type": "string"}},
        "champion_comparison": {"type": "array", "items": {"type": "string"}},
        "hypothesis_status": {
            "type": "string",
            "enum": ["supported", "partially_supported", "not_supported", "unclear"],
        },
        "what_fem_supported": {"type": "array", "items": {"type": "string"}},
        "what_fem_failed": {"type": "array", "items": {"type": "string"}},
        "hypothesis_ledger_updates": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["claim", "evidence_for", "evidence_against", "status", "action"],
                "properties": {
                    "claim": {"type": "string"},
                    "evidence_for": {"type": "array", "items": {"type": "string"}},
                    "evidence_against": {"type": "array", "items": {"type": "string"}},
                    "status": {
                        "type": "string",
                        "enum": ["supported", "partially_supported", "not_supported", "unclear"],
                    },
                    "action": {"type": "string"},
                },
            },
        },
        "next_design_experiment": {
            "type": "object",
            "additionalProperties": False,
            "required": ["preserve_features", "perturb_features", "ablation_tests", "continue_or_revise_reason"],
            "properties": {
                "preserve_features": {"type": "array", "items": {"type": "string"}},
                "perturb_features": {"type": "array", "items": {"type": "string"}},
                "ablation_tests": {"type": "array", "items": {"type": "string"}},
                "continue_or_revise_reason": {"type": "string"},
            },
        },
        "next_round_updates": {"type": "array", "items": {"type": "string"}},
        "avoid_next_round": {"type": "array", "items": {"type": "string"}},
        "harness_issues": {"type": "array", "items": {"type": "string"}},
    },
}


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_tetris_recipe(recipe: dict[str, Any], *, requested_variants: int | None = None) -> list[str]:
    errors: list[str] = []
    for key in TETRIS_RECIPE_SCHEMA["required"]:
        if key not in recipe:
            errors.append(f"missing required key: {key}")
    if errors:
        return errors
    for key in ("family_name", "mechanistic_hypothesis", "falsification_rule"):
        if not _is_nonempty_string(recipe.get(key)):
            errors.append(f"{key} must be a nonempty string")
    for key in ("design_principles", "expected_observations"):
        values = recipe.get(key)
        if not isinstance(values, list) or not values or not all(_is_nonempty_string(v) for v in values):
            errors.append(f"{key} must be a nonempty list of strings")
    if not isinstance(recipe.get("design_subspace"), dict):
        errors.append("design_subspace must be an object")
    plan = recipe.get("variant_generation_plan")
    if not isinstance(plan, dict):
        errors.append("variant_generation_plan must be an object")
    else:
        count = plan.get("variant_count")
        if not isinstance(count, int) or count < 1:
            errors.append("variant_generation_plan.variant_count must be a positive integer")
        elif requested_variants is not None and count != requested_variants:
            errors.append(f"variant_generation_plan.variant_count must match requested n-variants {requested_variants}, got {count}")
        if not _is_nonempty_string(plan.get("strategy")):
            errors.append("variant_generation_plan.strategy must be a nonempty string")
    blocks = recipe.get("tetris_blocks")
    block_ids: set[str] = set()
    if not isinstance(blocks, list) or len(blocks) != BLOCK_COUNT:
        errors.append(f"tetris_blocks must contain exactly {BLOCK_COUNT} blocks")
    else:
        for idx, block in enumerate(blocks):
            if not isinstance(block, dict):
                errors.append(f"tetris_blocks[{idx}] must be an object")
                continue
            block_id = block.get("block_id")
            if not _is_nonempty_string(block_id):
                errors.append(f"tetris_blocks[{idx}].block_id must be a nonempty string")
            elif block_id in block_ids:
                errors.append(f"duplicate block_id: {block_id}")
            else:
                block_ids.add(block_id)
            if block.get("shape") not in ALLOWED_SHAPES:
                errors.append(f"tetris_blocks[{idx}].shape must be one of {ALLOWED_SHAPES}")
            if block.get("rotation") not in ALLOWED_ROTATIONS:
                errors.append(f"tetris_blocks[{idx}].rotation must be one of {ALLOWED_ROTATIONS}")
            anchor = block.get("anchor")
            if not isinstance(anchor, list) or len(anchor) != 2 or not all(isinstance(v, int) for v in anchor):
                errors.append(f"tetris_blocks[{idx}].anchor must be [integer_x, integer_y]")
            if not _is_nonempty_string(block.get("role")):
                errors.append(f"tetris_blocks[{idx}].role must be a nonempty string")
            if "dof_links" in block and (
                not isinstance(block["dof_links"], list) or not all(isinstance(v, str) for v in block["dof_links"])
            ):
                errors.append(f"tetris_blocks[{idx}].dof_links must be a list of strings")
    dofs = recipe.get("design_dofs")
    if not isinstance(dofs, list):
        errors.append("design_dofs must be a list")
    else:
        for idx, dof in enumerate(dofs):
            if not isinstance(dof, dict):
                errors.append(f"design_dofs[{idx}] must be an object")
                continue
            if not _is_nonempty_string(dof.get("name")):
                errors.append(f"design_dofs[{idx}].name must be a nonempty string")
            if dof.get("parameter") != "translate_blocks":
                errors.append(f"design_dofs[{idx}].parameter must be translate_blocks")
            ids = dof.get("block_ids")
            if not isinstance(ids, list) or not ids or not all(isinstance(v, str) for v in ids):
                errors.append(f"design_dofs[{idx}].block_ids must be a nonempty list of block ids")
            else:
                for block_id in ids:
                    if block_ids and block_id not in block_ids:
                        errors.append(f"design_dofs[{idx}].block_ids references unknown block: {block_id}")
            values = dof.get("values")
            if not isinstance(values, list) or not values:
                errors.append(f"design_dofs[{idx}].values must be a nonempty list")
            else:
                for v_idx, item in enumerate(values):
                    if not isinstance(item, dict) or set(item) != {"dx", "dy"}:
                        errors.append(f"design_dofs[{idx}].values[{v_idx}] must be {{'dx': int, 'dy': int}}")
                    elif not isinstance(item["dx"], int) or not isinstance(item["dy"], int):
                        errors.append(f"design_dofs[{idx}].values[{v_idx}] dx/dy must be integers")
            if not _is_nonempty_string(dof.get("purpose")):
                errors.append(f"design_dofs[{idx}].purpose must be a nonempty string")
    return errors


def validate_tetris_reflection(reflection: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for key in TETRIS_REFLECTION_SCHEMA["required"]:
        if key not in reflection:
            errors.append(f"missing required key: {key}")
    if errors:
        return errors
    if not _is_nonempty_string(reflection.get("reflection_summary")):
        errors.append("reflection_summary must be a nonempty string")
    if reflection.get("hypothesis_status") not in {"supported", "partially_supported", "not_supported", "unclear"}:
        errors.append("hypothesis_status must be supported, partially_supported, not_supported, or unclear")
    for key in (
        "evidence_used",
        "what_geometry_supported",
        "what_geometry_failed",
        "next_round_updates",
        "avoid_next_round",
        "harness_issues",
    ):
        if not isinstance(reflection.get(key), list) or not all(isinstance(v, str) for v in reflection.get(key, [])):
            errors.append(f"{key} must be a list of strings")
    return errors


def validate_tetris_fem_reflection(reflection: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for key in TETRIS_FEM_REFLECTION_SCHEMA["required"]:
        if key not in reflection:
            errors.append(f"missing required key: {key}")
    if errors:
        return errors
    if not _is_nonempty_string(reflection.get("reflection_summary")):
        errors.append("reflection_summary must be a nonempty string")
    if reflection.get("hypothesis_status") not in {"supported", "partially_supported", "not_supported", "unclear"}:
        errors.append("hypothesis_status must be supported, partially_supported, not_supported, or unclear")
    for key in (
        "evidence_used",
        "evidence_table",
        "champion_comparison",
        "what_fem_supported",
        "what_fem_failed",
        "next_round_updates",
        "avoid_next_round",
        "harness_issues",
    ):
        if not isinstance(reflection.get(key), list) or not all(isinstance(v, str) for v in reflection.get(key, [])):
            errors.append(f"{key} must be a list of strings")
    ledger = reflection.get("hypothesis_ledger_updates")
    if not isinstance(ledger, list):
        errors.append("hypothesis_ledger_updates must be a list")
    else:
        for idx, item in enumerate(ledger):
            if not isinstance(item, dict):
                errors.append(f"hypothesis_ledger_updates[{idx}] must be an object")
                continue
            for key in ("claim", "action"):
                if not _is_nonempty_string(item.get(key)):
                    errors.append(f"hypothesis_ledger_updates[{idx}].{key} must be a nonempty string")
            if item.get("status") not in {"supported", "partially_supported", "not_supported", "unclear"}:
                errors.append(f"hypothesis_ledger_updates[{idx}].status must be supported, partially_supported, not_supported, or unclear")
            for key in ("evidence_for", "evidence_against"):
                if not isinstance(item.get(key), list) or not all(isinstance(v, str) for v in item.get(key, [])):
                    errors.append(f"hypothesis_ledger_updates[{idx}].{key} must be a list of strings")
    experiment = reflection.get("next_design_experiment")
    if not isinstance(experiment, dict):
        errors.append("next_design_experiment must be an object")
    else:
        for key in ("preserve_features", "perturb_features", "ablation_tests"):
            if not isinstance(experiment.get(key), list) or not all(isinstance(v, str) for v in experiment.get(key, [])):
                errors.append(f"next_design_experiment.{key} must be a list of strings")
        if not _is_nonempty_string(experiment.get("continue_or_revise_reason")):
            errors.append("next_design_experiment.continue_or_revise_reason must be a nonempty string")
    return errors
