"""Proposal and reflection agents for the Tetris-52 protocol."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .region_schema import TETRIS_REGION_RECIPE_SCHEMA
from .schema import (
    TETRIS_FEM_REFLECTION_SCHEMA,
    TETRIS_RECIPE_SCHEMA,
    TETRIS_REFLECTION_SCHEMA,
    validate_tetris_fem_reflection,
    validate_tetris_recipe,
    validate_tetris_reflection,
)


TETRIS_REFLECTION_SYSTEM_PROMPT = (
    "You are a materials-design agent reflecting on deterministic geometry-only feedback "
    "for the Tetris-52 protocol. This is not FEM. Do not claim fracture performance. "
    "Use the geometry proxy evidence to assess whether the proposed subspace was compiled "
    "faithfully, remained diverse, and preserved the stated mechanism geometry."
)

TETRIS_FEM_REFLECTION_SYSTEM_PROMPT = (
    "You are a materials-design agent reflecting on real FEM feedback for the "
    "Tetris-52 protocol. Use only the provided evidence. Start from the "
    "evidence table before interpretation. Compare the current batch to the "
    "best design available in the provided campaign/global memory whenever "
    "that champion is present. If within_cycle_observation_state is provided, "
    "use it as the cumulative record of earlier batches in the same fixed "
    "subspace. During a cycle, you are an evidence recorder/interpreter only: "
    "the optimizer selects batches and you must not redesign geometry until "
    "the next cycle. Separate mechanism interpretation from concrete "
    "next-cycle geometry changes. The primary goal is higher fracture-energy-"
    "related performance; residual capacity is a secondary goal only when it "
    "does not hurt fracture energy. Do not invent unobserved crack paths or "
    "scores. For the next design step, explicitly classify what should be "
    "preserved, what should be perturbed locally, and what should be ablated. "
    "Do not silently remove a champion feature; if a feature is removed, list "
    "it as an ablation test and state what evidence would make that removal "
    "accepted or rejected."
)

TETRIS_REGION_REVISION_SYSTEM_PROMPT = (
    "You are revising a Tetris-52 region recipe after deterministic harness "
    "compilation failed to produce enough valid variants. Use only the provided "
    "geometry diagnostics. Prefer preserving the mechanistic hypothesis while "
    "changing the geometric realization, but you may revise the mechanism if it "
    "is not expressible in the current Tetris region language. Return one full "
    "region recipe JSON. Use only these exact pattern names: compact_cluster, "
    "empty_cluster, fragmented_cloud, horizontal_band, vertical_band, "
    "horizontal_stagger, vertical_stagger, diagonal_chain. Do not invent new "
    "pattern names. Do not provide exact block anchors. Do not claim FEM performance."
    " Preserve and repair mechanism_claims, champion_feature_audit, "
    "geometry_change_summary, and next_experiment fields so the revision remains auditable."
)

TETRIS_REGION_SCHEMA_REPAIR_SYSTEM_PROMPT = (
    "You are repairing an executable Tetris-52 region recipe JSON that failed "
    "schema validation. This is not a new design round. Preserve the agent's "
    "mechanistic hypothesis and geometry intent as much as possible, but correct "
    "the JSON so it follows the allowed executable vocabulary. Use only these "
    "exact pattern names: compact_cluster, empty_cluster, fragmented_cloud, "
    "horizontal_band, vertical_band, horizontal_stagger, vertical_stagger, "
    "diagonal_chain. Keep budgets summing to 13, use at most 3 regions, use at "
    "most 2 DOFs, and do not provide exact block anchors or FEM claims. Return "
    "one full corrected region recipe JSON. Include mechanism_claims, "
    "champion_feature_audit, geometry_change_summary, and next_experiment fields."
)


def template_recipe(*, n_variants: int) -> dict[str, Any]:
    return {
        "family_name": "staggered_tetromino_process_zone",
        "mechanistic_hypothesis": (
            "A staggered interior band of disconnected tetromino blocks can create a rich "
            "process-zone geometry while a few downstream blocks preserve a candidate load path."
        ),
        "design_principles": [
            "Use tetrominoes as explicit geometry, not as direct crack-effect claims.",
            "Keep the main field interior and visually fragmented.",
            "Use only one or two translations as design degrees of freedom.",
        ],
        "design_subspace": {
            "allowed_blocks": ["I", "O", "T", "L", "J", "S", "Z"],
            "primary_window": {"x0": 5, "x1": 16, "y0": 2, "y1": 7},
            "secondary_window": {"x0": 16, "x1": 18, "y0": 1, "y1": 7},
            "fixed_phase2_budget": {"tetromino_count": 13, "phase2_cells": 52},
        },
        "tetris_blocks": [
            {"block_id": "b00", "shape": "T", "rotation": 0, "anchor": [6, 3], "role": "central staggered process-zone block", "dof_links": []},
            {"block_id": "b01", "shape": "L", "rotation": 0, "anchor": [9, 2], "role": "central vertical deflection block", "dof_links": []},
            {"block_id": "b02", "shape": "J", "rotation": 0, "anchor": [12, 4], "role": "downstream offset block", "dof_links": []},
            {"block_id": "b03", "shape": "S", "rotation": 0, "anchor": [14, 2], "role": "movable upper trigger-like geometry", "dof_links": ["upper_trigger_offset"]},
            {"block_id": "b04", "shape": "Z", "rotation": 0, "anchor": [5, 5], "role": "lower staggered interface block", "dof_links": []},
            {"block_id": "b05", "shape": "O", "rotation": 0, "anchor": [10, 6], "role": "compact downstream island", "dof_links": []},
            {"block_id": "b06", "shape": "I", "rotation": 90, "anchor": [16, 4], "role": "short downstream remnant candidate", "dof_links": []},
            {"block_id": "b07", "shape": "T", "rotation": 180, "anchor": [3, 2], "role": "upstream context block", "dof_links": []},
            {"block_id": "b08", "shape": "L", "rotation": 90, "anchor": [2, 5], "role": "movable upstream lower block", "dof_links": ["lower_context_offset"]},
            {"block_id": "b09", "shape": "S", "rotation": 90, "anchor": [17, 1], "role": "far downstream upper block", "dof_links": []},
            {"block_id": "b10", "shape": "I", "rotation": 0, "anchor": [11, 1], "role": "short horizontal upper island", "dof_links": []},
            {"block_id": "b11", "shape": "O", "rotation": 0, "anchor": [17, 6], "role": "far downstream lower island", "dof_links": []},
            {"block_id": "b12", "shape": "Z", "rotation": 90, "anchor": [1, 1], "role": "upper interior offset block", "dof_links": []},
        ],
        "design_dofs": [
            {
                "name": "upper_trigger_offset",
                "parameter": "translate_blocks",
                "block_ids": ["b03"],
                "values": [{"dx": 0, "dy": 0}, {"dx": 0, "dy": -1}, {"dx": 0, "dy": 1}],
                "purpose": "Move one upper block vertically to test corridor offset without changing the whole mechanism.",
            },
            {
                "name": "lower_context_offset",
                "parameter": "translate_blocks",
                "block_ids": ["b08"],
                "values": [{"dx": 0, "dy": 0}, {"dx": 0, "dy": 1}, {"dx": 0, "dy": -1}],
                "purpose": "Move one upstream lower block vertically to vary early process-zone fragmentation.",
            },
        ],
        "variant_generation_plan": {
            "variant_count": n_variants,
            "strategy": "Enumerate the two translation DOFs by mixed-radix cycling while keeping all other blocks fixed.",
        },
        "expected_observations": [
            "Geometry feedback should show valid variants with nonzero Hamming diversity.",
            "Good candidates should avoid long continuous horizontal phase-2 runs.",
            "The selected variants should preserve the staggered process-zone idea.",
        ],
        "falsification_rule": (
            "If most variants overlap, leave the grid, collapse into one continuous wall, or have no geometric diversity, "
            "then this recipe failed as an agent-harness proposal."
        ),
    }


class TemplateTetrisAgent:
    def propose_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        return template_recipe(n_variants=n_variants)

    def propose_region_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        return template_region_recipe(n_variants=n_variants)

    def revise_region_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        recipe = template_region_recipe(n_variants=n_variants)
        recipe["revision_level"] = "geometry_repair"
        recipe["revision_reason"] = "Template revision returns a known-valid region recipe after a compile failure."
        recipe["what_changed"] = [
            "Used broader material regions with a proven-valid block budget.",
            "Kept the geometry in region/pattern/DOF language for harness compilation.",
        ]
        return recipe

    def repair_region_recipe(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        recipe = template_region_recipe(n_variants=n_variants)
        recipe["revision_level"] = "geometry_repair"
        recipe["revision_reason"] = "Template schema repair returns a known-valid executable recipe."
        recipe["what_changed"] = [
            "Repaired the executable recipe contract using allowed pattern names and valid budgets.",
        ]
        return recipe

    def reflect(self, *, payload: dict[str, Any]) -> dict[str, Any]:
        feedback = payload.get("geometry_mock_feedback", {})
        family = feedback.get("family_metrics", {}) if isinstance(feedback, dict) else {}
        return {
            "reflection_summary": "Template reflection confirms the agent-only Tetris loop can compile, score geometry proxies, and reflect.",
            "evidence_used": [
                f"validity_rate={family.get('validity_rate', 'unknown')}",
                f"selected_variant_count={len(feedback.get('selected_variant_ids', [])) if isinstance(feedback, dict) else 0}",
            ],
            "hypothesis_status": "unclear",
            "what_geometry_supported": ["The template recipe generated inspectable tetromino variants."],
            "what_geometry_failed": ["Template mode does not make scientific claims."],
            "next_round_updates": ["Use OpenAI mode or later FEM feedback for real mechanism updates."],
            "avoid_next_round": ["Do not interpret geometry proxy feedback as fracture performance."],
            "harness_issues": [],
        }

    def reflect_fem(self, *, payload: dict[str, Any]) -> dict[str, Any]:
        feedback = payload.get("tetris_fem_feedback", {})
        best = feedback.get("rankings", {}).get("best_by_score", []) if isinstance(feedback, dict) else []
        best_id = best[0].get("variant_id", "unknown") if best else "unknown"
        return {
            "reflection_summary": "Template FEM reflection records the FEM feedback handoff without making new scientific claims.",
            "evidence_used": [f"best_variant={best_id}", f"feedback_type={feedback.get('evidence_type', 'unknown')}"],
            "evidence_table": [
                f"current_batch_best={best_id}",
                "template mode did not interpret physical crack histories",
            ],
            "champion_comparison": [
                "Template mode cannot compare mechanism features; OpenAI mode should compare against the campaign champion.",
            ],
            "hypothesis_status": "unclear",
            "what_fem_supported": [],
            "what_fem_failed": [],
            "hypothesis_ledger_updates": [
                {
                    "claim": "Template FEM handoff is structurally valid.",
                    "evidence_for": [f"best_variant={best_id}"],
                    "evidence_against": [],
                    "status": "unclear",
                    "action": "Use OpenAI mode for scientific interpretation.",
                }
            ],
            "next_design_experiment": {
                "preserve_features": ["Preserve the current recipe only as a smoke-test artifact."],
                "perturb_features": [],
                "ablation_tests": [],
                "continue_or_revise_reason": "Template reflection is for workflow validation, not mechanism learning.",
            },
            "next_round_updates": ["Use OpenAI mode for real FEM-informed mechanism updates."],
            "avoid_next_round": ["Do not over-interpret template feedback."],
            "harness_issues": [],
        }


class OpenAITetrisAgent:
    def __init__(self, *, model: str, system_prompt: str) -> None:
        self.model = model
        self.system_prompt = system_prompt

    def propose_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for --agent openai") from exc
        user_payload = dict(payload)
        user_payload["requested_variant_count"] = n_variants
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": json.dumps(user_payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_mechanism_recipe",
                    "strict": False,
                    "schema": TETRIS_RECIPE_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        return json.loads(text)

    def propose_region_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for --agent openai") from exc
        user_payload = dict(payload)
        user_payload["requested_variant_count"] = n_variants
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": json.dumps(user_payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_region_recipe",
                    "strict": False,
                    "schema": TETRIS_REGION_RECIPE_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        return json.loads(text)

    def revise_region_family(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI geometry revision")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for OpenAI geometry revision") from exc
        user_payload = dict(payload)
        user_payload["requested_variant_count"] = n_variants
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": TETRIS_REGION_REVISION_SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(user_payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_region_recipe_revision",
                    "strict": False,
                    "schema": TETRIS_REGION_RECIPE_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        return json.loads(text)

    def repair_region_recipe(self, *, n_variants: int, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI schema repair")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for OpenAI schema repair") from exc
        user_payload = dict(payload)
        user_payload["requested_variant_count"] = n_variants
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": TETRIS_REGION_SCHEMA_REPAIR_SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(user_payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_region_recipe_schema_repair",
                    "strict": False,
                    "schema": TETRIS_REGION_RECIPE_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        return json.loads(text)

    def reflect(self, *, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI reflection")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for OpenAI reflection") from exc
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": TETRIS_REFLECTION_SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_geometry_reflection",
                    "strict": True,
                    "schema": TETRIS_REFLECTION_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        reflection = json.loads(text)
        errors = validate_tetris_reflection(reflection)
        if errors:
            raise RuntimeError("OpenAI Tetris reflection failed validation:\n  - " + "\n  - ".join(errors))
        return reflection

    def reflect_fem(self, *, payload: dict[str, Any]) -> dict[str, Any]:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI FEM reflection")
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for OpenAI FEM reflection") from exc
        response = OpenAI(api_key=api_key).responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": TETRIS_FEM_REFLECTION_SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
            ],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "tetris_fem_reflection",
                    "strict": True,
                    "schema": TETRIS_FEM_REFLECTION_SCHEMA,
                }
            },
        )
        text = getattr(response, "output_text", None)
        if not text:
            raise RuntimeError("OpenAI response did not include output_text")
        reflection = json.loads(text)
        errors = validate_tetris_fem_reflection(reflection)
        if errors:
            raise RuntimeError("OpenAI Tetris FEM reflection failed validation:\n  - " + "\n  - ".join(errors))
        return reflection


def load_system_prompt() -> str:
    return (Path(__file__).with_name("prompts") / "tetris_mechanism_system.md").read_text(encoding="utf-8")


def load_region_system_prompt() -> str:
    return (Path(__file__).with_name("prompts") / "tetris_region_system.md").read_text(encoding="utf-8")


def template_region_recipe(*, n_variants: int) -> dict[str, Any]:
    return {
        "family_name": "region_horizontal_stagger_cluster_context",
        "mechanistic_hypothesis": (
            "A horizontal-stagger interior tetromino process zone can create an alternating "
            "offset geometry, while an explicit empty gap prevents the family from "
            "collapsing into one continuous filled mass."
        ),
        "mechanism_claims": [
            {
                "claim": "Alternating horizontal islands are a traceable way to test crack-row interaction.",
                "why_plausible_from_evidence": "Template mode has no FEM evidence; this is a smoke-test claim for the protocol contract.",
                "geometry_feature_required": "horizontal_stagger primary region with separated islands",
                "fem_metric_expected_to_improve": "not evaluated in template mode",
                "falsification_signal": "the harness cannot preserve the staggered geometry or generates wall-like variants",
            }
        ],
        "design_principles": [
            "Agent describes regions and DOFs; harness owns exact packing.",
            "Use one primary material motif, one empty/protected gap, and one secondary material motif.",
            "Keep DOFs region-level so every concrete block remains harness-generated and legal.",
        ],
        "champion_feature_audit": {
            "champion_reference": "no prior champion available in template mode",
            "preserved_features": [],
            "removed_features": [],
            "new_features": [
                "horizontal_stagger primary region",
                "explicit empty_cluster gap",
                "compact secondary context region",
            ],
            "removed_feature_is_ablation": False,
            "why_removal_is_allowed": "No prior champion feature is being removed in this first template proposal.",
        },
        "geometry_change_summary": {
            "preserved": [],
            "changed": [],
            "removed": [],
            "why_this_is_not_silent": "Template mode has no prior design memory, so there are no prior geometry changes to audit.",
        },
        "regions": [
            {
                "name": "interior_ladder",
                "purpose": "Primary staggered process-zone region with disconnected offset islands.",
                "x_range": [3, 13],
                "y_range": [1, 7],
                "block_budget": 9,
                "allowed_shapes": ["T", "L", "J", "S", "Z", "O"],
                "pattern": "horizontal_stagger",
                "spacing_preference": "alternating left/right horizontal islands as y changes",
            },
            {
                "name": "empty_mid_gap",
                "purpose": "Protected empty corridor that keeps the staggered field from becoming one filled mass.",
                "x_range": [8, 9],
                "y_range": [2, 6],
                "block_budget": 0,
                "allowed_shapes": [],
                "pattern": "empty_cluster",
                "spacing_preference": "must remain phase-1/empty",
            },
            {
                "name": "secondary_support",
                "purpose": "Short secondary support islands, not a continuous bar.",
                "x_range": [15, 18],
                "y_range": [2, 6],
                "block_budget": 4,
                "allowed_shapes": ["I", "O", "L", "J"],
                "pattern": "compact_cluster",
                "spacing_preference": "compact but disconnected from the primary ladder",
            },
        ],
        "design_dofs": [
            {
                "name": "ladder_x_shift",
                "parameter": "x_shift",
                "region_names": ["interior_ladder"],
                "values": [-1, 0, 1],
                "purpose": "Move the primary ladder window upstream or downstream while preserving its mechanism.",
            },
            {
                "name": "support_y_shift",
                "parameter": "y_shift",
                "region_names": ["secondary_support"],
                "values": [-1, 0, 1, 0],
                "purpose": "Move the downstream support islands up or down to vary their relation to the crack corridor.",
            },
        ],
        "variant_generation_plan": {
            "variant_count": n_variants,
            "strategy": "Enumerate region-level DOF values by mixed-radix cycling; harness compiles exact legal tetromino anchors.",
        },
        "next_experiment": {
            "control_design": "first valid compiled template variant",
            "perturbation": "shift the primary ladder and secondary support windows using the two declared DOFs",
            "ablation": "none in template mode; real campaigns should name any removed champion feature here",
            "success_metric": "pre-FEM success is valid diverse compilation; FEM success is not evaluated in template mode",
            "failure_metric": "invalid variants, wall-like variants, or loss of the declared staggered region allocation",
        },
        "expected_observations": [
            "All variants should compile to exactly 13 legal tetrominoes and 52 phase-2 cells.",
            "Hamming diversity should be nonzero because the region windows shift.",
            "The generated designs should preserve the declared region allocation and mechanism labels.",
        ],
        "falsification_rule": (
            "The region recipe fails if the compiler cannot place the requested block budgets, if variants collapse into a wall, "
            "or if region DOFs do not produce visible geometric diversity."
        ),
    }
