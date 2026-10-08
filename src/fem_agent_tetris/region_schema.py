"""Schema and validation for region-level Tetris recipes."""

from __future__ import annotations

from typing import Any

from .blocks import ALLOWED_SHAPES, BLOCK_COUNT


REGION_PATTERNS = (
    "compact_cluster",
    "empty_cluster",
    "fragmented_cloud",
    "horizontal_band",
    "vertical_band",
    "horizontal_stagger",
    "vertical_stagger",
    "diagonal_chain",
)
LEGACY_REGION_PATTERN_ALIASES = {
    "staggered_ladder": "horizontal_stagger",
    "fragmented_band": "horizontal_band",
    "two_window_ligament": "horizontal_band",
    "two_lane_horizontal": "horizontal_band",
    "two_lane_vertical": "vertical_band",
    "downstream_support": "compact_cluster",
    "sparse_islands": "fragmented_cloud",
}
ACCEPTED_REGION_PATTERNS = REGION_PATTERNS + tuple(LEGACY_REGION_PATTERN_ALIASES)
REGION_DOF_PARAMETERS = ("x_shift", "y_shift", "stagger", "corridor_width", "density_bias")


TETRIS_REGION_RECIPE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "family_name",
        "mechanistic_hypothesis",
        "mechanism_claims",
        "design_principles",
        "champion_feature_audit",
        "geometry_change_summary",
        "regions",
        "design_dofs",
        "variant_generation_plan",
        "next_experiment",
        "expected_observations",
        "falsification_rule",
    ],
    "properties": {
        "family_name": {"type": "string"},
        "mechanistic_hypothesis": {"type": "string"},
        "mechanism_claims": {
            "type": "array",
            "minItems": 1,
            "maxItems": 3,
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "claim",
                    "why_plausible_from_evidence",
                    "geometry_feature_required",
                    "fem_metric_expected_to_improve",
                    "falsification_signal",
                ],
                "properties": {
                    "claim": {"type": "string"},
                    "why_plausible_from_evidence": {"type": "string"},
                    "geometry_feature_required": {"type": "string"},
                    "fem_metric_expected_to_improve": {"type": "string"},
                    "falsification_signal": {"type": "string"},
                },
            },
        },
        "revision_level": {"type": "string", "enum": ["geometry_repair", "mechanism_preserving_redesign", "hypothesis_revision"]},
        "revision_reason": {"type": "string"},
        "what_changed": {"type": "array", "items": {"type": "string"}},
        "design_principles": {"type": "array", "items": {"type": "string"}},
        "champion_feature_audit": {
            "type": "object",
            "additionalProperties": False,
            "required": [
                "champion_reference",
                "preserved_features",
                "removed_features",
                "new_features",
                "removed_feature_is_ablation",
                "why_removal_is_allowed",
            ],
            "properties": {
                "champion_reference": {"type": "string"},
                "preserved_features": {"type": "array", "items": {"type": "string"}},
                "removed_features": {"type": "array", "items": {"type": "string"}},
                "new_features": {"type": "array", "items": {"type": "string"}},
                "removed_feature_is_ablation": {"type": "boolean"},
                "why_removal_is_allowed": {"type": "string"},
            },
        },
        "geometry_change_summary": {
            "type": "object",
            "additionalProperties": False,
            "required": ["preserved", "changed", "removed", "why_this_is_not_silent"],
            "properties": {
                "preserved": {"type": "array", "items": {"type": "string"}},
                "changed": {"type": "array", "items": {"type": "string"}},
                "removed": {"type": "array", "items": {"type": "string"}},
                "why_this_is_not_silent": {"type": "string"},
            },
        },
        "regions": {
            "type": "array",
            "minItems": 1,
            "maxItems": 3,
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "purpose", "x_range", "y_range", "block_budget", "allowed_shapes", "pattern"],
                "properties": {
                    "name": {"type": "string"},
                    "purpose": {"type": "string"},
                    "x_range": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer"}},
                    "y_range": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer"}},
                    "block_budget": {"type": "integer", "minimum": 0},
                    "allowed_shapes": {"type": "array", "items": {"type": "string", "enum": list(ALLOWED_SHAPES)}},
                    "pattern": {"type": "string", "enum": list(ACCEPTED_REGION_PATTERNS)},
                    "spacing_preference": {"type": "string"},
                },
            },
        },
        "design_dofs": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["name", "parameter", "region_names", "values", "purpose"],
                "properties": {
                    "name": {"type": "string"},
                    "parameter": {"type": "string", "enum": list(REGION_DOF_PARAMETERS)},
                    "region_names": {"type": "array", "items": {"type": "string"}},
                    "values": {"type": "array", "items": {"type": "integer"}},
                    "purpose": {"type": "string"},
                },
            },
        },
        "variant_generation_plan": {"type": "object"},
        "next_experiment": {
            "type": "object",
            "additionalProperties": False,
            "required": ["control_design", "perturbation", "ablation", "success_metric", "failure_metric"],
            "properties": {
                "control_design": {"type": "string"},
                "perturbation": {"type": "string"},
                "ablation": {"type": "string"},
                "success_metric": {"type": "string"},
                "failure_metric": {"type": "string"},
            },
        },
        "expected_observations": {"type": "array", "items": {"type": "string"}},
        "falsification_rule": {"type": "string"},
    },
}


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_range(value: Any, *, upper: int) -> bool:
    return (
        isinstance(value, list)
        and len(value) == 2
        and all(isinstance(item, int) for item in value)
        and 0 <= value[0] <= value[1] <= upper
    )


def validate_region_recipe(recipe: dict[str, Any], *, requested_variants: int | None = None) -> list[str]:
    errors: list[str] = []
    for key in TETRIS_REGION_RECIPE_SCHEMA["required"]:
        if key not in recipe:
            errors.append(f"missing required key: {key}")
    if errors:
        return errors
    for key in ("family_name", "mechanistic_hypothesis", "falsification_rule"):
        if not _nonempty_string(recipe.get(key)):
            errors.append(f"{key} must be a nonempty string")
    claims = recipe.get("mechanism_claims")
    if not isinstance(claims, list) or not claims:
        errors.append("mechanism_claims must be a nonempty list")
    elif len(claims) > 3:
        errors.append("mechanism_claims must contain at most three claims")
    else:
        claim_keys = (
            "claim",
            "why_plausible_from_evidence",
            "geometry_feature_required",
            "fem_metric_expected_to_improve",
            "falsification_signal",
        )
        for idx, claim in enumerate(claims):
            if not isinstance(claim, dict):
                errors.append(f"mechanism_claims[{idx}] must be an object")
                continue
            for key in claim_keys:
                if not _nonempty_string(claim.get(key)):
                    errors.append(f"mechanism_claims[{idx}].{key} must be a nonempty string")
    audit = recipe.get("champion_feature_audit")
    if not isinstance(audit, dict):
        errors.append("champion_feature_audit must be an object")
    else:
        for key in ("champion_reference", "why_removal_is_allowed"):
            if not _nonempty_string(audit.get(key)):
                errors.append(f"champion_feature_audit.{key} must be a nonempty string")
        for key in ("preserved_features", "removed_features", "new_features"):
            values = audit.get(key)
            if not isinstance(values, list) or not all(_nonempty_string(v) for v in values):
                errors.append(f"champion_feature_audit.{key} must be a list of strings")
        if not isinstance(audit.get("removed_feature_is_ablation"), bool):
            errors.append("champion_feature_audit.removed_feature_is_ablation must be a boolean")
    change_summary = recipe.get("geometry_change_summary")
    if not isinstance(change_summary, dict):
        errors.append("geometry_change_summary must be an object")
    else:
        for key in ("preserved", "changed", "removed"):
            values = change_summary.get(key)
            if not isinstance(values, list) or not all(_nonempty_string(v) for v in values):
                errors.append(f"geometry_change_summary.{key} must be a list of strings")
        if not _nonempty_string(change_summary.get("why_this_is_not_silent")):
            errors.append("geometry_change_summary.why_this_is_not_silent must be a nonempty string")
    if "revision_level" in recipe and recipe["revision_level"] not in {
        "geometry_repair",
        "mechanism_preserving_redesign",
        "hypothesis_revision",
    }:
        errors.append("revision_level must be geometry_repair, mechanism_preserving_redesign, or hypothesis_revision")
    if "revision_reason" in recipe and not _nonempty_string(recipe.get("revision_reason")):
        errors.append("revision_reason must be a nonempty string when provided")
    if "what_changed" in recipe:
        changed = recipe.get("what_changed")
        if not isinstance(changed, list) or not changed or not all(_nonempty_string(v) for v in changed):
            errors.append("what_changed must be a nonempty list of strings when provided")
    for key in ("design_principles", "expected_observations"):
        values = recipe.get(key)
        if not isinstance(values, list) or not values or not all(_nonempty_string(v) for v in values):
            errors.append(f"{key} must be a nonempty list of strings")
    plan = recipe.get("variant_generation_plan")
    if not isinstance(plan, dict):
        errors.append("variant_generation_plan must be an object")
    else:
        count = plan.get("variant_count")
        if not isinstance(count, int) or count < 1:
            errors.append("variant_generation_plan.variant_count must be a positive integer")
        elif requested_variants is not None and count != requested_variants:
            errors.append(f"variant_generation_plan.variant_count must match requested n-variants {requested_variants}, got {count}")
        if not _nonempty_string(plan.get("strategy")):
            errors.append("variant_generation_plan.strategy must be a nonempty string")
    experiment = recipe.get("next_experiment")
    if not isinstance(experiment, dict):
        errors.append("next_experiment must be an object")
    else:
        for key in ("control_design", "perturbation", "ablation", "success_metric", "failure_metric"):
            if not _nonempty_string(experiment.get(key)):
                errors.append(f"next_experiment.{key} must be a nonempty string")
    regions = recipe.get("regions")
    region_names: set[str] = set()
    budget_sum = 0
    if not isinstance(regions, list) or not regions:
        errors.append("regions must be a nonempty list")
    elif len(regions) > 3:
        errors.append("regions must contain at most 3 regions for traceable v1 recipes")
    else:
        for idx, region in enumerate(regions):
            if not isinstance(region, dict):
                errors.append(f"regions[{idx}] must be an object")
                continue
            name = region.get("name")
            if not _nonempty_string(name):
                errors.append(f"regions[{idx}].name must be a nonempty string")
            elif name in region_names:
                errors.append(f"duplicate region name: {name}")
            else:
                region_names.add(name)
            if not _nonempty_string(region.get("purpose")):
                errors.append(f"regions[{idx}].purpose must be a nonempty string")
            if not _valid_range(region.get("x_range"), upper=19):
                errors.append(f"regions[{idx}].x_range must be [x0, x1] within 0..19")
            if not _valid_range(region.get("y_range"), upper=8):
                errors.append(f"regions[{idx}].y_range must be [y0, y1] within 0..8")
            pattern = region.get("pattern")
            budget = region.get("block_budget")
            if not isinstance(budget, int) or budget < 0:
                errors.append(f"regions[{idx}].block_budget must be a nonnegative integer")
            elif pattern == "empty_cluster" and budget != 0:
                errors.append(f"regions[{idx}].block_budget must be 0 for empty_cluster")
            elif pattern != "empty_cluster" and budget < 1:
                errors.append(f"regions[{idx}].block_budget must be positive unless pattern is empty_cluster")
            else:
                budget_sum += budget
            shapes = region.get("allowed_shapes")
            if pattern == "empty_cluster":
                if not isinstance(shapes, list) or not all(shape in ALLOWED_SHAPES for shape in shapes):
                    errors.append(f"regions[{idx}].allowed_shapes must be a list of tetromino shapes, or [] for empty_cluster")
            elif not isinstance(shapes, list) or not shapes or not all(shape in ALLOWED_SHAPES for shape in shapes):
                errors.append(f"regions[{idx}].allowed_shapes must be a nonempty list of tetromino shapes")
            if pattern not in ACCEPTED_REGION_PATTERNS:
                errors.append(f"regions[{idx}].pattern `{pattern}` must be one of {REGION_PATTERNS}")
            if "spacing_preference" in region and not isinstance(region["spacing_preference"], str):
                errors.append(f"regions[{idx}].spacing_preference must be a string")
    if regions and budget_sum != BLOCK_COUNT:
        errors.append(f"region block budgets must sum to {BLOCK_COUNT}, got {budget_sum}")
    dofs = recipe.get("design_dofs")
    if not isinstance(dofs, list):
        errors.append("design_dofs must be a list")
    elif len(dofs) > 2:
        errors.append("design_dofs must contain at most two DOFs for interpretable v1 region recipes")
    else:
        for idx, dof in enumerate(dofs):
            if not isinstance(dof, dict):
                errors.append(f"design_dofs[{idx}] must be an object")
                continue
            if not _nonempty_string(dof.get("name")):
                errors.append(f"design_dofs[{idx}].name must be a nonempty string")
            if dof.get("parameter") not in REGION_DOF_PARAMETERS:
                errors.append(f"design_dofs[{idx}].parameter must be one of {REGION_DOF_PARAMETERS}")
            names = dof.get("region_names")
            if not isinstance(names, list) or not names or not all(isinstance(name, str) for name in names):
                errors.append(f"design_dofs[{idx}].region_names must be a nonempty list of region names")
            else:
                for name in names:
                    if region_names and name not in region_names:
                        errors.append(f"design_dofs[{idx}].region_names references unknown region: {name}")
            values = dof.get("values")
            if not isinstance(values, list) or not values or not all(isinstance(value, int) for value in values):
                errors.append(f"design_dofs[{idx}].values must be a nonempty list of integers")
            if not _nonempty_string(dof.get("purpose")):
                errors.append(f"design_dofs[{idx}].purpose must be a nonempty string")
    return errors
