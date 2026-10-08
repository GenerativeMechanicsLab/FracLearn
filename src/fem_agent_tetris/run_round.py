"""CLI runner for one agent-only Tetris-52 protocol round."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .agents import OpenAITetrisAgent, TemplateTetrisAgent, load_region_system_prompt, load_system_prompt
from .blocks import BLOCK_COUNT
from .compiler import compile_tetris_family
from .feedback import build_geometry_mock_feedback, select_variants
from .knowledge import KNOWLEDGE_MODES, load_neutral_observation_context
from .region_compiler import compile_region_family
from .region_schema import validate_region_recipe
from .render import render_family_figures
from .report import agent_info_flow_markdown, tetris_round_report
from .schema import validate_tetris_recipe, validate_tetris_reflection
from tetris52_paper_v2.contracts import normalize_system_goal
from tetris52_paper_v2.learning_contract import build_learning_contract, evaluate_learning_contract


REPO_ROOT = Path(__file__).resolve().parents[1]


def _experiment_root() -> Path:
    return Path(os.environ.get("MATERIAL_AGENT_TETRIS_EXPERIMENT_ROOT", REPO_ROOT / "experiments_tetris")).resolve()


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _load_optional_json(path_text: str | None) -> dict[str, Any] | None:
    if not path_text or path_text == "none":
        return None
    path = Path(path_text).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"context file not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def _split_context_paths(path_text: str | None) -> list[str]:
    if not path_text or path_text == "none":
        return []
    return [item.strip() for item in path_text.split(",") if item.strip() and item.strip() != "none"]


def _load_optional_fem_feedback(path_text: str | None) -> dict[str, Any] | None:
    paths = _split_context_paths(path_text)
    if not paths:
        return None
    records: list[dict[str, Any]] = []
    resolved_paths: list[str] = []
    for path_item in paths:
        path = Path(path_item).expanduser().resolve()
        if not path.exists():
            raise SystemExit(f"context file not found: {path}")
        records.append(json.loads(path.read_text(encoding="utf-8")))
        resolved_paths.append(str(path))
    if len(records) == 1:
        return records[0]
    return _aggregate_fem_feedback(records, source_files=resolved_paths)


def _aggregate_fem_feedback(records: list[dict[str, Any]], *, source_files: list[str]) -> dict[str, Any]:
    selected_designs: list[dict[str, Any]] = []
    batch_summaries: list[dict[str, Any]] = []
    for batch_index, record in enumerate(records):
        designs = record.get("selected_designs", []) if isinstance(record, dict) else []
        if not isinstance(designs, list):
            designs = []
        for design in designs:
            if not isinstance(design, dict):
                continue
            enriched = dict(design)
            enriched["source_feedback_index"] = batch_index
            enriched["source_feedback_file"] = source_files[batch_index]
            selected_designs.append(enriched)
        numeric_scores = [
            float(design.get("score"))
            for design in designs
            if isinstance(design, dict) and isinstance(design.get("score"), int | float)
        ]
        batch_summaries.append(
            {
                "source_feedback_index": batch_index,
                "source_feedback_file": source_files[batch_index],
                "protocol": record.get("protocol") if isinstance(record, dict) else "",
                "variant_count": len(designs),
                "ok_count": sum(1 for design in designs if isinstance(design, dict) and design.get("status") == "ok"),
                "best_score": max(numeric_scores) if numeric_scores else None,
                "worst_score": min(numeric_scores) if numeric_scores else None,
            }
        )
    scored = [item for item in selected_designs if isinstance(item.get("score"), int | float)]
    best_by_score = sorted(scored, key=lambda item: float(item["score"]), reverse=True)
    worst_by_score = sorted(scored, key=lambda item: float(item["score"]))
    return {
        "protocol": "tetris52_fem_feedback_aggregate_v1",
        "evidence_type": "aggregated_previous_round_fem_feedback",
        "source_files": source_files,
        "source_count": len(records),
        "agent_recipe_summary": records[0].get("agent_recipe_summary", {}) if records else {},
        "selected_designs": selected_designs,
        "rankings": {
            "best_by_score": best_by_score[:5],
            "worst_by_score": worst_by_score[:5],
        },
        "summary": {
            "batch_count": len(records),
            "selected_design_count": len(selected_designs),
            "ok_count": sum(1 for item in selected_designs if item.get("status") == "ok"),
            "failed_count": sum(1 for item in selected_designs if item.get("status") not in {"ok", "dry_run"}),
            "best_score": float(best_by_score[0]["score"]) if best_by_score else None,
            "worst_score": float(worst_by_score[0]["score"]) if worst_by_score else None,
        },
        "batch_summaries": batch_summaries,
        "agent_use_instruction": (
            "This object aggregates all FEM batches from the previous agent-declared subspace. "
            "Use the rankings and selected_designs as evidence for the next mechanism/design-subspace proposal."
        ),
    }


def _compact_reflection_record(record: dict[str, Any] | None) -> dict[str, Any] | None:
    if record is None:
        return None
    if "reflection" in record:
        return {
            "reflection": record.get("reflection"),
            "validation_errors": record.get("validation_errors", []),
        }
    return record


def _load_optional_fem_reflection(path_text: str | None) -> dict[str, Any] | None:
    paths = _split_context_paths(path_text)
    if not paths:
        return None
    records: list[dict[str, Any]] = []
    resolved_paths: list[str] = []
    for path_item in paths:
        path = Path(path_item).expanduser().resolve()
        if not path.exists():
            raise SystemExit(f"context file not found: {path}")
        records.append(json.loads(path.read_text(encoding="utf-8")))
        resolved_paths.append(str(path))
    compact = [_compact_reflection_record(record) for record in records]
    if len(compact) == 1:
        return compact[0]
    reflections = []
    for index, record in enumerate(compact):
        reflection = record.get("reflection", {}) if isinstance(record, dict) else {}
        reflections.append(
            {
                "source_reflection_index": index,
                "source_reflection_file": resolved_paths[index],
                "hypothesis_status": reflection.get("hypothesis_status", "") if isinstance(reflection, dict) else "",
                "reflection_summary": reflection.get("reflection_summary", "") if isinstance(reflection, dict) else "",
                "next_round_updates": reflection.get("next_round_updates", []) if isinstance(reflection, dict) else [],
                "avoid_next_round": reflection.get("avoid_next_round", []) if isinstance(reflection, dict) else [],
                "validation_errors": record.get("validation_errors", []) if isinstance(record, dict) else [],
            }
        )
    return {
        "protocol": "tetris52_fem_reflection_aggregate_v1",
        "source_files": resolved_paths,
        "source_count": len(records),
        "reflections": reflections,
        "agent_use_instruction": (
            "These are the agent's own prior FEM reflections from one or more batches. "
            "Use them as memory, but resolve conflicts using the underlying FEM feedback."
        ),
    }


def _build_payload(*, run_id: str, round_index: int, n_variants: int, select_count: int) -> dict[str, Any]:
    return {
        "protocol": "tetris_mechanism_v1",
        "agent_task": "Propose one clear mechanism-level Tetris design family for agent/harness debugging without FEM.",
        "run_id": run_id,
        "round_index": round_index,
        "grid": {"nx": 20, "ny": 9},
        "phase2_budget": {"tetromino_blocks": 13, "phase2_cells": 52},
        "allowed_shapes": ["I", "O", "T", "L", "J", "S", "Z"],
        "allowed_rotations": [0, 90, 180, 270],
        "requested_variant_count": n_variants,
        "requested_selected_count": select_count,
        "fixed_guidance": [
            "Separate mechanistic hypothesis from concrete geometry.",
            "Use exactly 13 executable tetromino block placements.",
            "Use one or two explicit translate_blocks design DOFs.",
            "Do not claim FEM performance; this round only tests harness translation and geometry feedback.",
        ],
        "output_contract_summary": {
            "required_recipe_keys": [
                "family_name",
                "mechanistic_hypothesis",
                "design_principles",
                "design_subspace",
                "tetris_blocks",
                "design_dofs",
                "variant_generation_plan",
                "expected_observations",
                "falsification_rule",
            ]
        },
    }


def _build_region_payload(*, run_id: str, round_index: int, n_variants: int, select_count: int) -> dict[str, Any]:
    return {
        "protocol": "tetris_region_recipe_v1",
        "agent_task": (
            "Propose one clear mechanism-level Tetris region recipe. "
            "Do not provide exact block anchors; define regions, budgets, patterns, and region-level DOFs."
        ),
        "run_id": run_id,
        "round_index": round_index,
        "grid": {"nx": 20, "ny": 9},
        "phase2_budget": {"tetromino_blocks": 13, "phase2_cells": 52},
        "allowed_shapes": ["I", "O", "T", "L", "J", "S", "Z"],
        "allowed_patterns": [
            "compact_cluster",
            "empty_cluster",
            "fragmented_cloud",
            "horizontal_band",
            "vertical_band",
            "horizontal_stagger",
            "vertical_stagger",
            "diagonal_chain",
        ],
        "allowed_region_dof_parameters": ["x_shift", "y_shift", "stagger", "corridor_width", "density_bias"],
        "requested_variant_count": n_variants,
        "requested_selected_count": select_count,
        "fixed_guidance": [
            "Agent owns mechanism, regions, block budgets, and DOF meanings.",
            "Harness owns exact tetromino packing inside declared regions.",
            "Region block budgets must sum to exactly 13.",
            "Use 1-3 regions total for traceability.",
            "Preferred structure: primary material region, optional empty_cluster, optional secondary/context material region.",
            "Use at most two region-level DOFs.",
            "If prior FEM feedback is provided, use it as the only learning signal from earlier rounds.",
            "Between rounds, update the mechanism and design subspace based on evidence; do not manually assume new outside knowledge.",
            "Primary objective: improve fracture-energy-related FEM performance. Residual strength is secondary unless fracture energy is not hurt.",
            "Before revising geometry, compare the proposed change against the campaign/global champion if one is provided.",
            "If a learning_contract is provided, use it as the active control/perturb/ablate contract for this cycle.",
            "Preserve champion features unless you explicitly frame their removal as an ablation test.",
            "A next design cycle should contain preserve, perturb, and/or ablate logic; do not silently collapse the subspace.",
            "Use mechanism_claims to tie each physical claim to a required geometry feature, FEM metric family, and falsification signal.",
            "Use champion_feature_audit to state preserved, removed, and new features relative to any supplied champion.",
            "Use geometry_change_summary to name any meaningful geometry change, especially region pattern changes, as repair, perturbation, or ablation.",
            "Use next_experiment to define the control design, perturbation, ablation, success metric, and failure metric.",
            "Keep the proposed subspace constructible: broad regions, moderate budgets, and modest DOFs usually compile better than narrow high-budget corridors.",
            "If you use a small context region, give it enough area and avoid making it fully compete with a large primary region.",
            "Do not claim FEM performance; this round only tests harness translation and geometry feedback.",
        ],
        "tetris_constructibility_guidance": {
            "purpose": (
                "These are Tetris-packing heuristics only. They help the agent express a mechanism "
                "as an executable subspace without changing the physical hypothesis."
            ),
            "practical_rules": [
                "Prefer one broad primary material region plus at most one empty_cluster and one secondary/context region.",
                "Avoid asking one narrow region to contain 10+ tetrominoes unless it spans enough x and y room for legal rotations.",
                "For horizontal_stagger and vertical_stagger, use generous height/width because alternating lanes need clearance.",
                "If an empty_cluster cuts through a material region, reduce that material budget or broaden the remaining material region.",
                "Small secondary/context regions should be placed in a clearly available area and should usually have flexible allowed_shapes.",
                "Use DOF values that keep all shifted regions in bounds and do not make the empty_cluster collide with most material placements.",
                "When geometry diagnostics mention repeated partial placement, repair by broadening that region, lowering its budget, increasing allowed_shapes, or moving competing regions apart.",
            ],
            "not_physics_rules": [
                "These rules do not say what fracture mechanism is best.",
                "They should not force compact designs or remove scientifically motivated diversity.",
                "They only reduce invalid proposals that cannot be compiled into 13 legal tetrominoes.",
            ],
        },
        "output_contract_summary": {
            "required_recipe_keys": [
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
            ]
        },
    }


def _feature_key(text: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(text or "").lower()).strip("_")


def _recipe_features(recipe: dict[str, Any]) -> list[str]:
    """Extract coarse, auditable geometry features from a region recipe."""
    regions = recipe.get("regions", [])
    dofs = recipe.get("design_dofs", [])
    features: set[str] = set()
    if isinstance(regions, list):
        material_regions = [r for r in regions if isinstance(r, dict) and r.get("pattern") != "empty_cluster"]
        features.add(f"region_count:{len(regions)}")
        features.add(f"material_region_count:{len(material_regions)}")
        if len(material_regions) > 1:
            features.add("uses_secondary_material_region")
        for region in regions:
            if not isinstance(region, dict):
                continue
            pattern = str(region.get("pattern", ""))
            if pattern:
                features.add(f"pattern:{pattern}")
                features.add(f"uses_{pattern}")
            name = _feature_key(region.get("name"))
            if name:
                features.add(f"region_name:{name}")
            if pattern == "empty_cluster":
                features.add("has_empty_cluster")
            x_range = region.get("x_range")
            y_range = region.get("y_range")
            if isinstance(y_range, list) and len(y_range) == 2 and y_range[0] <= 4 <= y_range[1]:
                features.add("intersects_centerline_y4")
            if isinstance(y_range, list) and len(y_range) == 2 and y_range[0] <= 5 and y_range[1] >= 3:
                features.add("intersects_crack_corridor_y3_y5")
            if isinstance(x_range, list) and len(x_range) == 2:
                if x_range[0] <= 3:
                    features.add("near_left_entry")
                if x_range[1] >= 16:
                    features.add("near_right_exit")
    if isinstance(dofs, list):
        for dof in dofs:
            if not isinstance(dof, dict):
                continue
            parameter = dof.get("parameter")
            if parameter:
                features.add(f"dof_parameter:{parameter}")
    return sorted(features)


def _important_features(features: set[str]) -> set[str]:
    """Keep only features whose silent removal is scientifically meaningful."""
    important: set[str] = set()
    for feature in features:
        if feature.startswith("pattern:"):
            important.add(feature)
        elif feature in {
            "has_empty_cluster",
            "uses_secondary_material_region",
            "intersects_centerline_y4",
            "intersects_crack_corridor_y3_y5",
            "near_left_entry",
            "near_right_exit",
        }:
            important.add(feature)
    return important


def _find_reference_round(previous_fem_feedback: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(previous_fem_feedback, dict):
        return {}
    observations = previous_fem_feedback.get("observations")
    if not isinstance(observations, dict):
        return {}
    rounds = observations.get("rounds", [])
    if not isinstance(rounds, list) or not rounds:
        return {}
    learning_state = previous_fem_feedback.get("learning_state")
    champion = learning_state.get("global_champion") if isinstance(learning_state, dict) else None
    champion_run = champion.get("source_run_id") if isinstance(champion, dict) else None
    if champion_run:
        for row in rounds:
            if isinstance(row, dict) and row.get("source_run") == champion_run:
                return row
    for row in reversed(rounds):
        if isinstance(row, dict):
            return row
    return {}


def _declared_feature_text(recipe: dict[str, Any]) -> str:
    audit = recipe.get("champion_feature_audit")
    values: list[str] = []
    if isinstance(audit, dict):
        for key in ("preserved_features", "removed_features", "new_features"):
            if isinstance(audit.get(key), list):
                values.extend(str(item) for item in audit[key])
        values.append(str(audit.get("why_removal_is_allowed", "")))
    change_summary = recipe.get("geometry_change_summary")
    if isinstance(change_summary, dict):
        for key in ("preserved", "changed", "removed"):
            if isinstance(change_summary.get(key), list):
                values.extend(str(item) for item in change_summary[key])
        values.append(str(change_summary.get("why_this_is_not_silent", "")))
    return " ".join(_feature_key(item) for item in values)


def _region_pattern_map(recipe: dict[str, Any]) -> dict[str, str]:
    regions = recipe.get("regions", [])
    if not isinstance(regions, list):
        return {}
    patterns: dict[str, str] = {}
    for region in regions:
        if not isinstance(region, dict):
            continue
        name = region.get("name")
        pattern = region.get("pattern")
        if isinstance(name, str) and isinstance(pattern, str):
            patterns[name] = pattern
    return patterns


def _declared_change_mentions(change_text: str, *tokens: str) -> bool:
    return all(_feature_key(token) in change_text for token in tokens if token)


def proposal_memory_diff(recipe: dict[str, Any], previous_fem_feedback: dict[str, Any] | None) -> dict[str, Any]:
    """Compare the new proposal against the memory champion/latest reference."""
    reference = _find_reference_round(previous_fem_feedback)
    current_features = set(_recipe_features(recipe))
    reference_features = set(_recipe_features(reference))
    removed = sorted(reference_features - current_features)
    added = sorted(current_features - reference_features)
    preserved = sorted(reference_features & current_features)
    audit = recipe.get("champion_feature_audit") if isinstance(recipe.get("champion_feature_audit"), dict) else {}
    declared_text = _declared_feature_text(recipe)
    reference_patterns = _region_pattern_map(reference)
    current_patterns = _region_pattern_map(recipe)
    changed_region_patterns = [
        {
            "region": name,
            "before": before,
            "after": current_patterns[name],
            "declared": _declared_change_mentions(declared_text, name, before, current_patterns[name]),
        }
        for name, before in sorted(reference_patterns.items())
        if name in current_patterns and current_patterns[name] != before
    ]
    added_pattern_features = sorted(feature.removeprefix("pattern:") for feature in added if feature.startswith("pattern:"))
    removed_pattern_features = sorted(feature.removeprefix("pattern:") for feature in removed if feature.startswith("pattern:"))
    possible_pattern_replacements = [
        {
            "before": before,
            "after": after,
            "declared": _declared_change_mentions(declared_text, before, after),
        }
        for before in removed_pattern_features
        for after in added_pattern_features
    ]
    removed_important = sorted(_important_features(set(removed)))
    undeclared_removed = [
        feature for feature in removed_important if _feature_key(feature) not in declared_text
    ]
    undeclared_changed_patterns = [
        f"{item['region']}: {item['before']} -> {item['after']}"
        for item in changed_region_patterns
        if not item["declared"]
    ]
    undeclared_pattern_replacements = [
        f"{item['before']} -> {item['after']}"
        for item in possible_pattern_replacements
        if not item["declared"] and _feature_key(item["before"]) in {_feature_key(feature) for feature in removed_important}
    ]
    removed_is_ablation = bool(audit.get("removed_feature_is_ablation")) if isinstance(audit, dict) else False
    silent_ablation_warnings: list[str] = []
    pattern_replacement_before = {
        f"pattern:{item['before']}" for item in possible_pattern_replacements if item.get("declared")
    }
    undeclared_nonreplacement_removed = [
        feature for feature in undeclared_removed if feature not in pattern_replacement_before
    ]
    if reference and removed_important and undeclared_nonreplacement_removed and not removed_is_ablation:
        silent_ablation_warnings.append(
            "The proposal removes reference/champion geometry features without a declared ablation audit: "
            + ", ".join(undeclared_nonreplacement_removed)
        )
    if reference and (undeclared_changed_patterns or undeclared_pattern_replacements):
        silent_ablation_warnings.append(
            "The proposal changes reference/champion geometry features without a declared geometry_change_summary: "
            + ", ".join(undeclared_changed_patterns + undeclared_pattern_replacements)
        )
    return {
        "protocol": "tetris52_proposal_memory_diff_v1",
        "reference_available": bool(reference),
        "reference_source_run": reference.get("source_run", ""),
        "reference_family_name": reference.get("family_name", ""),
        "current_family_name": recipe.get("family_name", ""),
        "reference_features": sorted(reference_features),
        "current_features": sorted(current_features),
        "preserved_features": preserved,
        "removed_features": removed,
        "added_features": added,
        "important_removed_features": removed_important,
        "undeclared_removed_features": undeclared_removed,
        "undeclared_nonreplacement_removed_features": undeclared_nonreplacement_removed,
        "changed_region_patterns": changed_region_patterns,
        "possible_pattern_replacements": possible_pattern_replacements,
        "undeclared_changed_patterns": undeclared_changed_patterns,
        "undeclared_pattern_replacements": undeclared_pattern_replacements,
        "agent_declared_removed_feature_is_ablation": removed_is_ablation,
        "silent_ablation_warnings": silent_ablation_warnings,
        "readiness_effect": "needs_agent_revision" if silent_ablation_warnings else "none",
    }


def _write_variant_outputs(round_dir: Path, variants: list[dict[str, Any]]) -> None:
    variants_dir = round_dir / "variants"
    variants_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    for variant in variants:
        _write_json(variants_dir / f"design_{variant['variant_index']:03d}.json", variant)
        rows.append(
            {
                "variant_id": variant["variant_id"],
                "variant_index": variant["variant_index"],
                "valid": variant["valid"],
                "phase2_cells": len(variant["phase2_cells"]),
                "validation_errors": "; ".join(variant.get("validation_errors", [])),
            }
        )
    with (round_dir / "variants_table.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["variant_id", "variant_index", "valid", "phase2_cells", "validation_errors"])
        writer.writeheader()
        writer.writerows(rows)


def _validation_report(recipe_errors: list[str], expanded: dict[str, Any]) -> dict[str, Any]:
    return {
        "recipe_errors": recipe_errors,
        "variant_count": expanded["family_metrics"]["variant_count"],
        "valid_variant_count": expanded["family_metrics"]["valid_variant_count"],
        "invalid_variants": [
            {
                "variant_id": variant["variant_id"],
                "dof_state": variant.get("dof_state", {}),
                "validation_errors": variant.get("validation_errors", []),
                "validation_diagnostics": variant.get("validation_diagnostics", {}),
            }
            for variant in expanded["variants"]
            if not variant["valid"]
        ],
    }


def _normalize_region_recipe(recipe: dict[str, Any], *, requested_variants: int) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    normalized = copy.deepcopy(recipe)
    records: list[dict[str, Any]] = []
    plan = normalized.get("variant_generation_plan")
    if not isinstance(plan, dict):
        return normalized, records

    if not isinstance(plan.get("variant_count"), int):
        for alias in ("target_variant_count", "requested_variant_count", "n_variants"):
            if isinstance(plan.get(alias), int):
                records.append(
                    {
                        "field": "variant_generation_plan.variant_count",
                        "before": None,
                        "after": requested_variants,
                        "source_field": f"variant_generation_plan.{alias}",
                        "source_value": plan.get(alias),
                        "reason": (
                            "Normalize executable variant-count metadata from an agent alias "
                            "without changing mechanism or geometry."
                        ),
                    }
                )
                plan["variant_count"] = requested_variants
                break
    if isinstance(plan.get("variant_count"), int) and plan.get("variant_count") != requested_variants:
        records.append(
            {
                "field": "variant_generation_plan.variant_count",
                "before": plan.get("variant_count"),
                "after": requested_variants,
                "reason": "Normalize metadata to the executable requested variant count without changing mechanism or geometry.",
            }
        )
        plan["variant_count"] = requested_variants
    regions = normalized.get("regions")
    if isinstance(regions, list):
        from .region_schema import ACCEPTED_REGION_PATTERNS

        accepted = set(ACCEPTED_REGION_PATTERNS)
        for index, region in enumerate(regions):
            if not isinstance(region, dict) or region.get("pattern") is not None:
                continue
            spacing = region.get("spacing_preference")
            if isinstance(spacing, str) and spacing in accepted:
                records.append(
                    {
                        "field": f"regions[{index}].pattern",
                        "before": None,
                        "after": spacing,
                        "source_field": f"regions[{index}].spacing_preference",
                        "source_value": spacing,
                        "reason": (
                            "Normalize a schema-level pattern value that the agent placed in "
                            "spacing_preference without changing region geometry."
                        ),
                    }
                )
                region["pattern"] = spacing
    return normalized, records


def _region_pattern_source(
    *,
    region: dict[str, Any],
    index: int,
    source_recipe: dict[str, Any] | None,
) -> tuple[str | None, str]:
    from .region_schema import ACCEPTED_REGION_PATTERNS

    accepted = set(ACCEPTED_REGION_PATTERNS)
    source_regions = source_recipe.get("regions", []) if isinstance(source_recipe, dict) else []
    if not isinstance(source_regions, list):
        source_regions = []
    region_name = region.get("name")
    if isinstance(region_name, str):
        for source_region in source_regions:
            if (
                isinstance(source_region, dict)
                and source_region.get("name") == region_name
                and source_region.get("pattern") in accepted
            ):
                return source_region.get("pattern"), "same_name_source_recipe"
    if index < len(source_regions):
        source_region = source_regions[index]
        if isinstance(source_region, dict) and source_region.get("pattern") in accepted:
            return source_region.get("pattern"), "same_index_source_recipe"
    spacing = region.get("spacing_preference")
    if isinstance(spacing, str) and spacing in accepted:
        return spacing, "spacing_preference"
    return None, ""


def _deterministic_region_schema_repair(
    recipe: dict[str, Any],
    *,
    source_recipe: dict[str, Any] | None,
    requested_variants: int,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Repair mechanical schema slips without inventing a new design.

    This is intentionally narrow: it restores pattern names dropped during an
    LLM schema repair, enforces empty-cluster bookkeeping, and balances block
    budgets across already-declared material regions. It does not add regions,
    move regions, change region purposes, or introduce new mechanisms.
    """

    repaired, records = _normalize_region_recipe(recipe, requested_variants=requested_variants)
    if not isinstance(repaired.get("geometry_change_summary"), dict):
        source_summary = source_recipe.get("geometry_change_summary") if isinstance(source_recipe, dict) else None
        if isinstance(source_summary, dict):
            repaired["geometry_change_summary"] = copy.deepcopy(source_summary)
            after = repaired["geometry_change_summary"]
            reason = "Restore geometry_change_summary that existed before schema repair."
        else:
            repaired["geometry_change_summary"] = {
                "preserved": [],
                "changed": [],
                "removed": [],
                "why_this_is_not_silent": (
                    "No prior geometry-change summary was supplied; the harness added this neutral placeholder "
                    "so schema repair can continue without changing geometry."
                ),
            }
            after = repaired["geometry_change_summary"]
            reason = "Add neutral geometry_change_summary placeholder required by the executable schema."
        records.append(
            {
                "field": "geometry_change_summary",
                "before": recipe.get("geometry_change_summary"),
                "after": after,
                "reason": reason,
            }
        )
    regions = repaired.get("regions")
    if not isinstance(regions, list):
        return repaired, records

    from .region_schema import ACCEPTED_REGION_PATTERNS

    accepted = set(ACCEPTED_REGION_PATTERNS)
    for index, region in enumerate(regions):
        if not isinstance(region, dict):
            continue
        if region.get("pattern") not in accepted:
            pattern, source = _region_pattern_source(region=region, index=index, source_recipe=source_recipe)
            if pattern:
                records.append(
                    {
                        "field": f"regions[{index}].pattern",
                        "before": region.get("pattern"),
                        "after": pattern,
                        "source": source,
                        "reason": (
                            "Restore an allowed pattern that was present before schema repair "
                            "or in spacing_preference; this preserves the declared region intent."
                        ),
                    }
                )
                region["pattern"] = pattern
        if region.get("pattern") == "empty_cluster":
            if region.get("block_budget") != 0:
                records.append(
                    {
                        "field": f"regions[{index}].block_budget",
                        "before": region.get("block_budget"),
                        "after": 0,
                        "reason": "empty_cluster is a void constraint and must carry zero tetromino blocks.",
                    }
                )
                region["block_budget"] = 0
            if region.get("allowed_shapes") != []:
                records.append(
                    {
                        "field": f"regions[{index}].allowed_shapes",
                        "before": region.get("allowed_shapes"),
                        "after": [],
                        "reason": "empty_cluster is a void constraint and must not declare tetromino shapes.",
                    }
                )
                region["allowed_shapes"] = []

    material_indices: list[int] = []
    for index, region in enumerate(regions):
        if not isinstance(region, dict):
            continue
        pattern = region.get("pattern")
        if pattern in accepted and pattern != "empty_cluster":
            material_indices.append(index)
            budget = region.get("block_budget")
            if not isinstance(budget, int) or budget < 1:
                records.append(
                    {
                        "field": f"regions[{index}].block_budget",
                        "before": budget,
                        "after": 1,
                        "reason": "Non-empty material regions must have at least one tetromino block.",
                    }
                )
                region["block_budget"] = 1

    if material_indices:
        budget_sum = sum(
            regions[index].get("block_budget", 0)
            for index in material_indices
            if isinstance(regions[index].get("block_budget"), int)
        )
        if budget_sum != BLOCK_COUNT:
            if budget_sum < BLOCK_COUNT:
                deficit = BLOCK_COUNT - budget_sum
                target = max(material_indices, key=lambda idx: int(regions[idx].get("block_budget", 0)))
                before = regions[target].get("block_budget", 0)
                regions[target]["block_budget"] = int(before) + deficit
                records.append(
                    {
                        "field": f"regions[{target}].block_budget",
                        "before": before,
                        "after": regions[target]["block_budget"],
                        "reason": (
                            f"Assign the missing {deficit} tetromino budget to the largest existing "
                            "material region so total region budgets remain exactly 13."
                        ),
                    }
                )
            else:
                excess = budget_sum - BLOCK_COUNT
                for target in sorted(material_indices, key=lambda idx: int(regions[idx].get("block_budget", 0)), reverse=True):
                    if excess <= 0:
                        break
                    before = int(regions[target].get("block_budget", 0))
                    removable = max(0, before - 1)
                    delta = min(excess, removable)
                    if delta <= 0:
                        continue
                    regions[target]["block_budget"] = before - delta
                    excess -= delta
                    records.append(
                        {
                            "field": f"regions[{target}].block_budget",
                            "before": before,
                            "after": regions[target]["block_budget"],
                            "reason": (
                                "Remove excess tetromino budget from existing material regions while "
                                "keeping each non-empty region positive."
                            ),
                        }
                    )
    return repaired, records


def _geometry_revision_payload(
    *,
    base_payload: dict[str, Any],
    recipe: dict[str, Any],
    expanded: dict[str, Any],
    feedback: dict[str, Any],
    revision_index: int,
    min_valid_variants: int,
    n_variants: int,
    best_valid_variant_count: int | None = None,
) -> dict[str, Any]:
    invalid = feedback.get("invalid_variant_diagnostics", {}) if isinstance(feedback, dict) else {}
    metrics = feedback.get("family_metrics", {}) if isinstance(feedback, dict) else {}
    return {
        "protocol": "tetris_region_geometry_revision_v1",
        "task": (
            "Revise the region-level geometry/subspace because the deterministic harness "
            "compiled too few valid variants. Return one full tetris_region_recipe_v1 JSON."
        ),
        "revision_index": revision_index,
        "requested_variant_count": n_variants,
        "required_min_valid_variants": min_valid_variants,
        "previous_valid_variant_count": expanded["family_metrics"]["valid_variant_count"],
        "best_valid_variant_count_so_far": (
            best_valid_variant_count
            if best_valid_variant_count is not None
            else expanded["family_metrics"]["valid_variant_count"]
        ),
        "previous_variant_count": expanded["family_metrics"]["variant_count"],
        "geometry_revision_policy": [
            "Prefer preserving the mechanistic hypothesis and repairing the geometry/subspace.",
            "You may change regions, region sizes, block budgets, patterns, allowed shapes, and DOF ranges.",
            "Preserve changes that already improved deterministic validity; do not replace a partially working recipe with a lower-validity recipe.",
            "Simplify only the specific failing DOF, region, or budget indicated by diagnostics; do not remove champion/reference features unless the proposal explicitly declares that removal as an ablation.",
            "You may change the mechanism only if the original mechanism is not expressible in this Tetris language.",
            "Use only exact allowed pattern names. Do not invent new pattern names.",
            "Do not hand-place exact block anchors.",
            "Do not claim FEM performance; this is a pre-FEM construction revision.",
        ],
        "requested_revision_metadata": {
            "revision_level": "geometry_repair | mechanism_preserving_redesign | hypothesis_revision",
            "revision_reason": "Briefly state why the previous proposal failed and why this revision should compile.",
            "what_changed": "List concrete geometry/subspace changes.",
        },
        "original_agent_task": base_payload.get("agent_task"),
        "fixed_guidance": base_payload.get("fixed_guidance", []),
        "allowed_patterns": base_payload.get("allowed_patterns", []),
        "allowed_patterns_exact_names_only": [
            "compact_cluster",
            "empty_cluster",
            "fragmented_cloud",
            "horizontal_band",
            "vertical_band",
            "horizontal_stagger",
            "vertical_stagger",
            "diagonal_chain",
        ],
        "allowed_region_dof_parameters": base_payload.get("allowed_region_dof_parameters", []),
        "previous_recipe": recipe,
        "harness_failure_summary": {
            "validity_rate": metrics.get("validity_rate"),
            "harness_assessment": metrics.get("harness_assessment", {}),
            "invalid_variant_count": invalid.get("invalid_variant_count"),
            "region_placement_failure_counts": invalid.get("region_placement_failure_counts", {}),
            "region_placement_failure_summary": invalid.get("region_placement_failure_summary", []),
            "dof_value_failure_counts": invalid.get("dof_value_failure_counts", {}),
            "recurring_overlap_pairs": invalid.get("recurring_overlap_pairs", {}),
            "recurring_out_of_bounds_blocks": invalid.get("recurring_out_of_bounds_blocks", {}),
            "invalid_variants": invalid.get("invalid_variants", [])[: min(6, len(invalid.get("invalid_variants", [])))],
        },
        "constructibility_revision_guidance": [
            "Preserve the mechanism when possible; revise the geometry language that made packing fail.",
            "For any region listed in region_placement_failure_summary, first broaden the region, reduce its block budget, or add flexible allowed_shapes.",
            "If a secondary/context region repeatedly places 0 blocks, separate it from the primary region or give it more area before changing the physics idea.",
            "If a DOF value repeatedly fails, narrow the DOF values instead of changing all regions.",
            "Do not replace a partially valid diverse subspace with a simpler recipe unless the simpler recipe improves valid_variant_count.",
        ],
    }


def _schema_repair_payload(
    *,
    base_payload: dict[str, Any],
    invalid_recipe: dict[str, Any],
    validation_errors: list[str],
    context: str,
    repair_index: int,
    n_variants: int,
) -> dict[str, Any]:
    return {
        "protocol": "tetris_region_schema_repair_v1",
        "task": (
            "Repair the executable JSON contract for a Tetris-52 region recipe. "
            "This is not a new design round; preserve the intended mechanism and geometry where possible."
        ),
        "context": context,
        "repair_index": repair_index,
        "requested_variant_count": n_variants,
        "validation_errors": validation_errors,
        "allowed_patterns_exact_names_only": [
            "compact_cluster",
            "empty_cluster",
            "fragmented_cloud",
            "horizontal_band",
            "vertical_band",
            "horizontal_stagger",
            "vertical_stagger",
            "diagonal_chain",
        ],
        "executable_rules": [
            "Use only exact allowed pattern names.",
            "Use 1-3 regions total.",
            "Region block budgets must sum to exactly 13.",
            "empty_cluster regions must have block_budget 0 and allowed_shapes [].",
            "Non-empty regions must have positive block_budget and nonempty allowed_shapes.",
            "Use at most two region-level DOFs.",
            "DOF parameters must be one of x_shift, y_shift, stagger, corridor_width, density_bias.",
            "Do not provide exact block anchors.",
            "Do not claim FEM performance.",
            "Include geometry_change_summary with preserved, changed, removed, and why_this_is_not_silent.",
        ],
        "original_agent_task": base_payload.get("agent_task"),
        "fixed_guidance": base_payload.get("fixed_guidance", []),
        "invalid_recipe": invalid_recipe,
    }


def _repair_region_schema_if_needed(
    *,
    agent: TemplateTetrisAgent | OpenAITetrisAgent,
    recipe: dict[str, Any],
    errors: list[str],
    base_payload: dict[str, Any],
    repair_root: Path,
    context: str,
    n_variants: int,
    max_repairs: int,
) -> tuple[dict[str, Any], list[str], list[dict[str, Any]]]:
    records: list[dict[str, Any]] = []
    current_recipe = recipe
    current_errors = list(errors)
    for repair_index in range(max_repairs):
        if not current_errors:
            break
        repair_dir = repair_root / f"repair_{repair_index:03d}"
        request = _schema_repair_payload(
            base_payload=base_payload,
            invalid_recipe=current_recipe,
            validation_errors=current_errors,
            context=context,
            repair_index=repair_index,
            n_variants=n_variants,
        )
        _write_json(repair_dir / "request.json", request)
        repaired = agent.repair_region_recipe(n_variants=n_variants, payload=request)
        repaired, normalization_records = _deterministic_region_schema_repair(
            repaired,
            source_recipe=current_recipe,
            requested_variants=n_variants,
        )
        repaired_errors = validate_region_recipe(repaired, requested_variants=n_variants)
        _write_json(repair_dir / "agent_region_output.json", repaired)
        _write_json(
            repair_dir / "validation_report.json",
            {"recipe_errors": repaired_errors, "deterministic_normalizations": normalization_records},
        )
        records.append(
            {
                "context": context,
                "repair_index": repair_index,
                "before_errors": current_errors,
                "after_errors": repaired_errors,
                "accepted": len(repaired_errors) <= len(current_errors),
                "repair_dir": str(repair_dir),
            }
        )
        if len(repaired_errors) > len(current_errors):
            break
        current_recipe = repaired
        current_errors = repaired_errors
    return current_recipe, current_errors, records


def _make_agent(agent_name: str, *, model: str, system_prompt: str) -> TemplateTetrisAgent | OpenAITetrisAgent:
    if agent_name == "template":
        return TemplateTetrisAgent()
    if agent_name == "openai":
        return OpenAITetrisAgent(model=model, system_prompt=system_prompt)
    raise SystemExit(f"unknown agent: {agent_name}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--round-index", type=int, default=0)
    parser.add_argument("--agent", choices=["template", "openai"], default="template")
    parser.add_argument("--model", default="gpt-5.4")
    parser.add_argument("--recipe-mode", choices=["exact_anchor", "region"], default=None)
    parser.add_argument("--n-variants", type=int, default=12)
    parser.add_argument("--select-count", type=int, default=5)
    parser.add_argument("--mode", choices=["propose_only"], default="propose_only")
    parser.add_argument("--knowledge", choices=KNOWLEDGE_MODES, default="none")
    parser.add_argument("--previous-fem-feedback", default="none", help="Path to prior tetris_fem_feedback.json, or none.")
    parser.add_argument("--previous-fem-reflection", default="none", help="Path to prior FEM reflection_output.json, or none.")
    parser.add_argument(
        "--campaign-directive",
        default="",
        help="Optional human-authored campaign-boundary instruction included verbatim in the agent payload.",
    )
    parser.add_argument(
        "--system-goal",
        default="full_score",
        help="Paper-v2 system goal id or JSON goal object. Defaults to full_score.",
    )
    parser.add_argument("--max-geometry-revisions", type=int, default=0)
    parser.add_argument("--min-valid-variants", type=int, default=None)
    parser.add_argument("--require-min-valid-variants", action="store_true")
    parser.add_argument("--max-schema-repairs", type=int, default=1)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)

    run_dir = _experiment_root() / args.run_id
    round_dir = run_dir / f"round_{args.round_index:03d}"
    if round_dir.exists() and not args.overwrite:
        raise SystemExit(f"round directory already exists; use --overwrite to replace: {round_dir}")
    if round_dir.exists() and args.overwrite:
        shutil.rmtree(round_dir)
    round_dir.mkdir(parents=True, exist_ok=True)

    recipe_mode = args.recipe_mode or ("region" if args.agent == "openai" else "exact_anchor")
    system_prompt = load_region_system_prompt() if recipe_mode == "region" else load_system_prompt()
    prompt_hash = hashlib.sha256(system_prompt.encode("utf-8")).hexdigest()[:16]
    payload = (
        _build_region_payload(
            run_id=args.run_id,
            round_index=args.round_index,
            n_variants=args.n_variants,
            select_count=args.select_count,
        )
        if recipe_mode == "region"
        else _build_payload(
            run_id=args.run_id,
            round_index=args.round_index,
            n_variants=args.n_variants,
            select_count=args.select_count,
        )
    )
    previous_fem_feedback = _load_optional_fem_feedback(args.previous_fem_feedback)
    previous_fem_reflection = _load_optional_fem_reflection(args.previous_fem_reflection)
    system_goal = normalize_system_goal(args.system_goal)
    payload["system_goal"] = {
        "role": (
            "Run-level objective for this paper-v2 campaign. Use this goal when choosing "
            "mechanism claims, expected FEM metrics, and success/failure criteria."
        ),
        "goal": system_goal.to_dict(),
    }
    knowledge_context, knowledge_sources = load_neutral_observation_context(args.knowledge)
    _write_text(round_dir / "prompt" / "knowledge_context.md", knowledge_context)
    if args.campaign_directive.strip():
        payload["campaign_directive"] = {
            "role": (
                "Human-authored campaign-boundary instruction. Follow this when choosing the mechanism "
                "and geometry subspace, while still obeying all protocol/schema constraints."
            ),
            "directive": args.campaign_directive.strip(),
        }
    if args.knowledge != "none":
        payload["prior_observation_context"] = {
            "knowledge_mode": args.knowledge,
            "role": (
                "Neutral prior FEM observations. Use these to form cautious physical intuition, "
                "not as direct templates or biased design instructions."
            ),
            "comparison_caveat": (
                "The prior observations use 54 phase-2 cells and unrestricted random-cluster geometry. "
                "The current task uses 52 phase-2 cells packed as 13 tetrominoes, so only qualitative physics transfer is appropriate."
            ),
            "required_agent_use": [
                "Infer what observations seem robust.",
                "Identify what is uncertain or non-transferable to Tetris-52.",
                "Choose one simple mechanism hypothesis to test.",
                "Project that mechanism into at most three regions and at most two DOFs.",
            ],
            "knowledge_markdown": knowledge_context,
            "sources": knowledge_sources,
        }
    if previous_fem_feedback or previous_fem_reflection:
        feedback_protocol = previous_fem_feedback.get("protocol") if isinstance(previous_fem_feedback, dict) else None
        if feedback_protocol == "tetris52_global_mechanism_memory_v1":
            feedback_role = (
                "Condition-specific cross-campaign mechanism memory. Use this as reusable evidence from earlier "
                "mechanism campaigns under the same knowledge condition. At a new campaign boundary, propose one "
                "clear new mechanism or a clearly justified continuation; do not mix knowledge conditions."
            )
        else:
            feedback_role = "FEM evidence from previous Tetris-52 round. Use this to revise the next mechanism/design subspace."
        payload["previous_round_evidence"] = {
            "feedback_role": feedback_role,
            "feedback_file": args.previous_fem_feedback,
            "reflection_file": args.previous_fem_reflection,
            "tetris_fem_feedback": previous_fem_feedback,
            "agent_fem_reflection": previous_fem_reflection,
        }
        learning_state = (
            previous_fem_feedback.get("learning_state")
            if isinstance(previous_fem_feedback, dict) and isinstance(previous_fem_feedback.get("learning_state"), dict)
            else None
        )
        learning_contract = None
        if isinstance(previous_fem_feedback, dict):
            existing_contract = previous_fem_feedback.get("learning_contract")
            learning_contract = existing_contract if isinstance(existing_contract, dict) else None
            if learning_contract is None:
                learning_contract = build_learning_contract(previous_fem_feedback, system_goal=system_goal.to_dict())
        if learning_contract:
            payload["learning_contract"] = learning_contract
            _write_json(round_dir / "learning_contract.json", learning_contract)
        payload["scientific_learning_protocol"] = {
            "protocol": "tetris52_evidence_first_learning_v1",
            "purpose": (
                "Make the next agent proposal a disciplined scientific design step: evidence first, "
                "then hypothesis update, then low-dimensional geometry proposal."
            ),
            "required_agent_actions": [
                "State what features of the campaign/global champion are preserved.",
                "State what features are perturbed locally.",
                "State any ablation tests explicitly; do not silently remove a champion feature.",
                "If the mechanism is still viable, keep the mechanism stable and revise only geometry/subspace.",
                "If the mechanism is falsified, say so in the falsification_rule and propose a new mechanism only at a campaign boundary.",
            ],
            "learning_state_from_memory": learning_state,
            "learning_contract_active": bool(learning_contract),
        }
    _write_text(round_dir / "prompt" / "system.md", system_prompt)
    _write_json(round_dir / "prompt" / "user_payload.json", payload)
    _write_json(
        run_dir / "run_config.json",
        {
            "protocol": "tetris_mechanism_v1",
            "agent": args.agent,
            "model": args.model,
            "mode": args.mode,
            "recipe_mode": recipe_mode,
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "knowledge": args.knowledge,
            "knowledge_sources": knowledge_sources,
            "phase2_cells": 52,
            "tetromino_blocks": 13,
            "previous_fem_feedback": args.previous_fem_feedback,
            "previous_fem_reflection": args.previous_fem_reflection,
            "campaign_directive": args.campaign_directive,
            "system_goal": system_goal.to_dict(),
            "max_geometry_revisions": args.max_geometry_revisions,
            "min_valid_variants": args.min_valid_variants,
            "require_min_valid_variants": args.require_min_valid_variants,
            "max_schema_repairs": args.max_schema_repairs,
        },
    )

    agent = _make_agent(args.agent, model=args.model, system_prompt=system_prompt)
    schema_repair_records: list[dict[str, Any]] = []
    if recipe_mode == "region":
        recipe = agent.propose_region_family(n_variants=args.n_variants, payload=payload)
        recipe, normalization_records = _deterministic_region_schema_repair(
            recipe,
            source_recipe=None,
            requested_variants=args.n_variants,
        )
        recipe_errors = validate_region_recipe(recipe, requested_variants=args.n_variants)
        _write_json(round_dir / "initial_agent_region_output.json", recipe)
        if normalization_records:
            _write_json(round_dir / "deterministic_normalizations.json", {"records": normalization_records})
        if recipe_errors and args.max_schema_repairs > 0:
            recipe, recipe_errors, repairs = _repair_region_schema_if_needed(
                agent=agent,
                recipe=recipe,
                errors=recipe_errors,
                base_payload=payload,
                repair_root=round_dir / "schema_repairs" / "initial_proposal",
                context="initial_proposal",
                n_variants=args.n_variants,
                max_repairs=args.max_schema_repairs,
            )
            schema_repair_records.extend(repairs)
        _write_json(round_dir / "agent_region_output.json", recipe)
    else:
        recipe = agent.propose_family(n_variants=args.n_variants, payload=payload)
        recipe_errors = validate_tetris_recipe(recipe, requested_variants=args.n_variants)
    _write_json(round_dir / "agent_output.json", recipe)
    _write_json(round_dir / "validation_report.json", {"recipe_errors": recipe_errors})
    if recipe_errors:
        raise SystemExit("Tetris recipe validation failed:\n  - " + "\n  - ".join(recipe_errors))

    expanded = (
        compile_region_family(recipe, n_variants=args.n_variants)
        if recipe_mode == "region"
        else compile_tetris_family(recipe, n_variants=args.n_variants)
    )
    min_valid_variants = args.min_valid_variants if args.min_valid_variants is not None else args.select_count
    revision_records: list[dict[str, Any]] = []
    if recipe_mode == "region" and args.max_geometry_revisions > 0:
        for revision_index in range(args.max_geometry_revisions):
            valid_count = int(expanded["family_metrics"]["valid_variant_count"])
            if valid_count >= min_valid_variants:
                break
            revision_dir = round_dir / "geometry_revisions" / f"revision_{revision_index:03d}"
            provisional_feedback = build_geometry_mock_feedback(recipe, expanded, selected_ids=[])
            revision_payload = _geometry_revision_payload(
                base_payload=payload,
                recipe=recipe,
                expanded=expanded,
                feedback=provisional_feedback,
                revision_index=revision_index,
                min_valid_variants=min_valid_variants,
                n_variants=args.n_variants,
                best_valid_variant_count=int(expanded["family_metrics"]["valid_variant_count"]),
            )
            _write_json(revision_dir / "request.json", revision_payload)
            revised_recipe = agent.revise_region_family(n_variants=args.n_variants, payload=revision_payload)
            revised_recipe, revision_normalizations = _deterministic_region_schema_repair(
                revised_recipe,
                source_recipe=recipe,
                requested_variants=args.n_variants,
            )
            revised_errors = validate_region_recipe(revised_recipe, requested_variants=args.n_variants)
            _write_json(revision_dir / "agent_region_output.json", revised_recipe)
            if revision_normalizations:
                _write_json(revision_dir / "deterministic_normalizations.json", {"records": revision_normalizations})
            if revised_errors and args.max_schema_repairs > 0:
                revised_recipe, revised_errors, repairs = _repair_region_schema_if_needed(
                    agent=agent,
                    recipe=revised_recipe,
                    errors=revised_errors,
                    base_payload=payload,
                    repair_root=revision_dir / "schema_repairs",
                    context=f"geometry_revision_{revision_index}",
                    n_variants=args.n_variants,
                    max_repairs=args.max_schema_repairs,
                )
                schema_repair_records.extend(repairs)
                _write_json(revision_dir / "agent_region_output.json", revised_recipe)
            if revised_errors:
                _write_json(revision_dir / "validation_report.json", {"recipe_errors": revised_errors})
                raise SystemExit("Tetris region revision validation failed:\n  - " + "\n  - ".join(revised_errors))
            revised_expanded = compile_region_family(revised_recipe, n_variants=args.n_variants)
            revised_valid_count = int(revised_expanded["family_metrics"]["valid_variant_count"])
            accepted_revision = revised_valid_count > valid_count or revised_valid_count >= min_valid_variants
            _write_json(revision_dir / "compiled_variants.json", revised_expanded)
            _write_json(revision_dir / "validation_report.json", _validation_report(revised_errors, revised_expanded))
            revision_records.append(
                {
                    "revision_index": revision_index,
                    "before_valid_variants": valid_count,
                    "after_valid_variants": revised_valid_count,
                    "accepted": accepted_revision,
                    "rejection_reason": (
                        ""
                        if accepted_revision
                        else "Rejected because it decreased deterministic valid-variant count; keeping previous best recipe."
                    ),
                    "revision_level": revised_recipe.get("revision_level", ""),
                    "revision_reason": revised_recipe.get("revision_reason", ""),
                    "what_changed": revised_recipe.get("what_changed", []),
                    "revision_dir": str(revision_dir.relative_to(round_dir)),
                    "schema_repair_count": sum(1 for record in schema_repair_records if record["context"] == f"geometry_revision_{revision_index}"),
                }
            )
            if accepted_revision:
                recipe = revised_recipe
                recipe_errors = revised_errors
                expanded = revised_expanded
                _write_json(round_dir / "agent_region_output.json", recipe)
                _write_json(round_dir / "agent_output.json", recipe)
            if int(expanded["family_metrics"]["valid_variant_count"]) >= min_valid_variants:
                break
    if revision_records:
        payload["geometry_revision_history"] = revision_records
        _write_json(round_dir / "geometry_revision_history.json", {"records": revision_records})
        _write_json(round_dir / "prompt" / "user_payload.json", payload)
    if schema_repair_records:
        payload["schema_repair_history"] = schema_repair_records
        _write_json(round_dir / "schema_repair_history.json", {"records": schema_repair_records})
        _write_json(round_dir / "prompt" / "user_payload.json", payload)
    _write_json(round_dir / "compiled_variants.json", expanded)
    _write_json(round_dir / "validation_report.json", _validation_report(recipe_errors, expanded))
    _write_variant_outputs(round_dir, expanded["variants"])
    figure_paths = render_family_figures(round_dir, expanded)
    selected = select_variants(expanded, select_count=args.select_count)
    selected_ids = [variant["variant_id"] for variant in selected]
    _write_json(round_dir / "selected_variants.json", {"selected_variant_ids": selected_ids, "selected_variants": selected})

    feedback = build_geometry_mock_feedback(recipe, expanded, selected_ids=selected_ids)
    memory_diff = proposal_memory_diff(recipe, previous_fem_feedback)
    learning_contract = payload.get("learning_contract") if isinstance(payload.get("learning_contract"), dict) else None
    contract_evaluation = evaluate_learning_contract(memory_diff, learning_contract, recipe)
    if memory_diff["silent_ablation_warnings"]:
        feedback["proposal_memory_diff"] = memory_diff
        assessment = feedback["family_metrics"]["harness_assessment"]
        assessment["status"] = "needs_agent_revision"
        assessment["reasons"].extend(memory_diff["silent_ablation_warnings"])
    else:
        feedback["proposal_memory_diff"] = memory_diff
    feedback["learning_contract_evaluation"] = contract_evaluation
    if contract_evaluation["verdict"] == "contract_fail":
        assessment = feedback["family_metrics"]["harness_assessment"]
        assessment["status"] = "needs_agent_revision"
        assessment["reasons"].extend(contract_evaluation.get("reasons", []))
    _write_json(round_dir / "learning_contract_evaluation.json", contract_evaluation)
    _write_json(round_dir / "proposal_diff_from_memory.json", memory_diff)
    _write_json(round_dir / "geometry_mock_feedback.json", feedback)
    reflection_payload = {
        "protocol": expanded["protocol"],
        "recipe_mode": recipe_mode,
        "feedback_type": "geometry_proxy_not_FEM",
        "recipe": recipe,
        "selected_variant_ids": selected_ids,
        "geometry_mock_feedback": feedback,
    }
    reflection = agent.reflect(payload=reflection_payload)
    reflection_errors = validate_tetris_reflection(reflection)
    _write_json(round_dir / "agent_reflection" / "reflection_output.json", {"reflection": reflection, "validation_errors": reflection_errors})
    if reflection_errors:
        raise SystemExit("Tetris reflection validation failed:\n  - " + "\n  - ".join(reflection_errors))

    report = tetris_round_report(
        run_id=args.run_id,
        round_index=args.round_index,
        recipe=recipe,
        expanded=expanded,
        feedback=feedback,
        reflection=reflection,
        figure_paths=figure_paths,
        selected_ids=selected_ids,
        prompt_hash=prompt_hash,
        payload=payload,
        proposal_diff=memory_diff,
    )
    _write_text(round_dir / "report.md", report)
    info_flow = agent_info_flow_markdown(
        run_id=args.run_id,
        round_index=args.round_index,
        system_prompt=system_prompt,
        payload=payload,
        recipe=recipe,
        expanded=expanded,
        feedback=feedback,
        reflection=reflection,
        selected_ids=selected_ids,
        prompt_hash=prompt_hash,
        proposal_diff=memory_diff,
    )
    _write_text(round_dir / "AGENT_INFO_FLOW.md", info_flow)

    print(f"wrote Tetris agent round: {round_dir}")
    print(f"valid variants: {expanded['family_metrics']['valid_variant_count']}/{expanded['family_metrics']['variant_count']}")
    print(f"selected: {', '.join(selected_ids) if selected_ids else 'none'}")
    print(f"report: {round_dir / 'report.md'}")
    if args.require_min_valid_variants and int(expanded["family_metrics"]["valid_variant_count"]) < min_valid_variants:
        raise SystemExit(
            "Tetris region recipe compiled too few valid variants after bounded revisions: "
            f"{expanded['family_metrics']['valid_variant_count']}/{min_valid_variants}. "
            "Inspect the report and ask the agent to revise the geometry/subspace before FEM."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
