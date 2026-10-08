"""Learning-contract helpers for Tetris-52 paper v2.

The contract is intentionally small: it turns compact campaign memory into a
control-design record plus preserve/perturb/ablate instructions for the next
agent call. It is agent-facing memory, not human audit.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from .contracts import ARTIFACT_AGENT_MEMORY, PROTOCOL_PREFIX, artifact_header, normalize_system_goal


def _feature_key(text: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(text or "").lower()).strip("_")


def recipe_features(recipe: dict[str, Any]) -> list[str]:
    """Extract coarse, auditable region-level features from a recipe/round."""
    regions = recipe.get("regions", [])
    dofs = recipe.get("design_dofs", [])
    features: set[str] = set()
    if isinstance(regions, list):
        material_regions = [row for row in regions if isinstance(row, dict) and row.get("pattern") != "empty_cluster"]
        features.add(f"region_count:{len(regions)}")
        features.add(f"material_region_count:{len(material_regions)}")
        if len(material_regions) > 1:
            features.add("uses_secondary_material_region")
        for region in regions:
            if not isinstance(region, dict):
                continue
            pattern = str(region.get("pattern") or "")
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
            if isinstance(dof, dict) and dof.get("parameter"):
                features.add(f"dof_parameter:{dof['parameter']}")
    return sorted(features)


def important_features(features: list[str] | set[str]) -> list[str]:
    """Return features whose silent removal is scientifically meaningful."""
    important: set[str] = set()
    for feature in features:
        if str(feature).startswith("pattern:"):
            important.add(str(feature))
        elif feature in {
            "has_empty_cluster",
            "uses_secondary_material_region",
            "intersects_centerline_y4",
            "intersects_crack_corridor_y3_y5",
            "near_left_entry",
            "near_right_exit",
        }:
            important.add(str(feature))
    return sorted(important)


def _observations(memory: dict[str, Any]) -> dict[str, Any]:
    observations = memory.get("observations")
    return observations if isinstance(observations, dict) else {}


def _learning_state(memory: dict[str, Any]) -> dict[str, Any]:
    state = memory.get("learning_state")
    return state if isinstance(state, dict) else {}


def _champion(memory: dict[str, Any]) -> dict[str, Any] | None:
    state = _learning_state(memory)
    for key in ("goal_champion", "global_champion"):
        row = state.get(key)
        if isinstance(row, dict) and (row.get("variant_id") or row.get("design_id")):
            return row
    rankings = _observations(memory).get("rankings")
    if isinstance(rankings, dict):
        for key in ("best_by_system_goal", "best_by_score"):
            rows = rankings.get(key)
            if isinstance(rows, list) and rows and isinstance(rows[0], dict):
                return rows[0]
    selected = _observations(memory).get("selected_designs")
    if isinstance(selected, list):
        for row in selected:
            if isinstance(row, dict) and (row.get("variant_id") or row.get("design_id")):
                return row
    return None


def _round_for_champion(memory: dict[str, Any], champion: dict[str, Any] | None) -> dict[str, Any]:
    rounds = _observations(memory).get("rounds")
    if not isinstance(rounds, list):
        return {}
    source_run = champion.get("source_run_id") if isinstance(champion, dict) else None
    if source_run:
        for row in rounds:
            if isinstance(row, dict) and row.get("source_run") == source_run:
                return row
    for row in reversed(rounds):
        if isinstance(row, dict):
            return row
    return {}


def _negative_moves(memory: dict[str, Any]) -> list[str]:
    negatives: list[str] = []
    state = _learning_state(memory)
    worst = state.get("current_worst_case")
    if isinstance(worst, dict) and (worst.get("variant_id") or worst.get("design_id")):
        negatives.append(
            "current_worst_case="
            + str(worst.get("variant_id") or worst.get("design_id"))
            + f" score={worst.get('score')}"
        )
    ledger = state.get("hypothesis_ledger")
    if isinstance(ledger, list):
        for row in ledger:
            if isinstance(row, dict) and row.get("status") in {"not_supported", "partially_supported", "unclear"}:
                text = row.get("action") or row.get("claim")
                if text:
                    negatives.append(str(text))
    reflections = memory.get("agent_reflections")
    if isinstance(reflections, list):
        for reflection in reflections[-3:]:
            if isinstance(reflection, dict):
                for item in reflection.get("avoid_next_round", []):
                    if isinstance(item, str) and item.strip():
                        negatives.append(item.strip())
    out: list[str] = []
    seen: set[str] = set()
    for item in negatives:
        key = item.lower()
        if key not in seen:
            out.append(item)
            seen.add(key)
    return out[:8]


def _latest_experiment(memory: dict[str, Any]) -> dict[str, Any]:
    state = _learning_state(memory)
    experiment = state.get("latest_design_experiment")
    return experiment if isinstance(experiment, dict) else {}


def _score_signature(champion: dict[str, Any]) -> dict[str, Any]:
    """Keep the champion's score evidence visible without expanding memory."""
    terms = champion.get("score_terms")
    metrics = champion.get("metrics")
    terms = terms if isinstance(terms, dict) else {}
    metrics = metrics if isinstance(metrics, dict) else {}
    keep_keys = [
        "score",
        "total_crack_surface",
        "work_to_target_extension",
        "residual_load_capacity",
        "edge_artifact_score",
        "largest_snap_nm",
        "instability_penalty",
        "off_path_penalty",
    ]
    signature: dict[str, Any] = {"score": champion.get("score")}
    for key in keep_keys[1:]:
        if key in terms:
            signature[key] = terms[key]
        elif key in metrics:
            signature[key] = metrics[key]
    return signature


def _control_reference_tokens(learning_contract: dict[str, Any]) -> list[str]:
    control = learning_contract.get("control_design")
    if not isinstance(control, dict):
        return []
    tokens = [
        control.get("variant_id"),
        control.get("design_id"),
        control.get("source_run_id"),
    ]
    out: list[str] = []
    seen: set[str] = set()
    for token in tokens:
        text = str(token or "").strip().lower()
        if text and text not in seen:
            out.append(text)
            seen.add(text)
    return out


def _proposal_declares_control(recipe: dict[str, Any] | None, learning_contract: dict[str, Any]) -> bool:
    """Check whether the agent declared a champion replay or near-replay control.

    This is intentionally a declaration check rather than a physics judgment.
    The FEM optimizer may still choose among valid variants, but post-s000 agent
    proposals must make the control experiment explicit.
    """
    if not isinstance(recipe, dict):
        return True
    fields = {
        "next_experiment": recipe.get("next_experiment"),
        "champion_feature_audit": recipe.get("champion_feature_audit"),
        "geometry_change_summary": recipe.get("geometry_change_summary"),
        "expected_observations": recipe.get("expected_observations"),
    }
    text = str(fields).lower()
    tokens = _control_reference_tokens(learning_contract)
    if tokens and any(token in text for token in tokens):
        return True
    control_words = [
        "exact champion replay",
        "exact replay",
        "near champion replay",
        "near-replay",
        "near replay",
        "champion control",
        "control/champion",
    ]
    return any(word in text for word in control_words)


def build_learning_contract(
    memory: dict[str, Any] | None,
    *,
    system_goal: str | dict[str, Any] | None = None,
    max_geometry_changes: int = 2,
) -> dict[str, Any] | None:
    """Build a compact next-cycle learning contract from campaign memory."""
    if not isinstance(memory, dict):
        return None
    champion = _champion(memory)
    if not champion:
        return None
    goal = normalize_system_goal(system_goal or memory.get("system_goal") or "full_score")
    champion_round = _round_for_champion(memory, champion)
    features = important_features(recipe_features(champion_round))
    latest_experiment = _latest_experiment(memory)
    unresolved = latest_experiment.get("continue_or_revise_reason") or (
        "Test whether local perturbations around the champion improve the selected system goal "
        "without silently removing champion features."
    )
    return {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_learning_contract_v1",
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "system_goal": goal.to_dict(),
        "control_design": {
            "variant_id": champion.get("variant_id"),
            "design_id": champion.get("design_id") or champion.get("variant_id"),
            "source_run_id": champion.get("source_run_id"),
            "source_round": champion_round.get("source_round"),
            "source_variant_index": champion.get("source_variant_index"),
            "source_feedback_file": champion.get("source_feedback_file"),
            "score": champion.get("score"),
            "score_terms": champion.get("score_terms", {}),
            "metrics": champion.get("metrics", {}),
        },
        "champion_score_signature": _score_signature(champion),
        "must_preserve_features": features,
        "allowed_change_modes": ["preserve", "local_perturbation", "explicit_ablation"],
        "max_geometry_changes": int(max_geometry_changes),
        "campaign_refinement_rule": {
            "scope": "within_campaign",
            "mechanism_switch_allowed": False,
            "target": "Improve or falsify the current campaign mechanism against its own champion.",
            "champion_control_required": True,
            "do_not_optimize_away": (
                "Do not remove champion score-producing features while correcting one weakness unless the "
                "proposal declares a controlled ablation."
            ),
        },
        "champion_control_requirement": {
            "required": True,
            "preferred": "exact_champion_replay",
            "fallback": "near_champion_replay",
            "instruction": (
                "The next subspace must include an exact replay of the champion when possible. "
                "If exact replay is not possible through the region recipe, include the closest valid "
                "near-replay and name how it differs from the champion."
            ),
            "required_declaration_fields": [
                "next_experiment.control_design",
                "champion_feature_audit.champion_reference",
                "geometry_change_summary.preserved",
            ],
        },
        "required_next_experiment": {
            "control_design": (
                "Exact or nearest-valid replay of "
                + str(champion.get("variant_id") or champion.get("design_id"))
            ),
            "perturbation": "Name one or two local geometry/DOF changes relative to the control.",
            "ablation": "Only remove a champion feature if this is explicitly an ablation test.",
            "success_metric": goal.primary_metric,
            "failure_metric": ", ".join(goal.avoid_metrics) or "score regression",
        },
        "success_criteria": {
            "primary": f"Beat the control design on {goal.primary_metric}.",
            "acceptable_secondary": "Or produce a cleaner near-equal control within 0.005 score if it removes a documented artifact.",
            "regression_signal": "Lower objective without clearer artifact/stability benefit.",
        },
        "known_negative_moves": _negative_moves(memory),
        "unresolved_test": unresolved,
        "agent_instruction": (
            "Inside this campaign, do not switch mechanisms. The next proposal must preserve the "
            "control-design mechanism unless explicitly ablated, include an exact or nearest-valid "
            "champion replay as the control, and classify every meaningful geometry change as "
            "preserve, local_perturbation, or explicit_ablation."
        ),
    }


def evaluate_learning_contract(
    proposal_diff: dict[str, Any],
    learning_contract: dict[str, Any] | None,
    recipe: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Turn proposal-memory diff diagnostics into a simple contract verdict."""
    if not learning_contract:
        return {
            "protocol": f"{PROTOCOL_PREFIX}_learning_contract_evaluation_v1",
            "verdict": "contract_pass",
            "reasons": ["No prior learning contract is available for this first cycle."],
            "should_block_fem": False,
        }
    silent = proposal_diff.get("silent_ablation_warnings", [])
    if silent:
        return {
            "protocol": f"{PROTOCOL_PREFIX}_learning_contract_evaluation_v1",
            "verdict": "contract_fail",
            "reasons": [str(item) for item in silent],
            "should_block_fem": True,
        }
    control_requirement = learning_contract.get("champion_control_requirement")
    if isinstance(control_requirement, dict) and control_requirement.get("required"):
        if not _proposal_declares_control(recipe, learning_contract):
            return {
                "protocol": f"{PROTOCOL_PREFIX}_learning_contract_evaluation_v1",
                "verdict": "contract_fail",
                "reasons": [
                    "missing_champion_control_declaration",
                    (
                        "Post-s000 proposals must declare an exact champion replay or nearest-valid "
                        "control before FEM."
                    ),
                ],
                "should_block_fem": True,
            }
    changed = []
    for key in ("important_removed_features", "changed_region_patterns", "possible_pattern_replacements"):
        values = proposal_diff.get(key)
        if isinstance(values, list) and values:
            changed.append(key)
    if changed:
        return {
            "protocol": f"{PROTOCOL_PREFIX}_learning_contract_evaluation_v1",
            "verdict": "contract_warning",
            "reasons": [
                "Champion/reference features changed, but the proposal declared the change as a perturbation or ablation.",
                "changed_fields=" + ",".join(changed),
            ],
            "should_block_fem": False,
        }
    return {
        "protocol": f"{PROTOCOL_PREFIX}_learning_contract_evaluation_v1",
        "verdict": "contract_pass",
        "reasons": ["No silent champion-feature removal detected."],
        "should_block_fem": False,
    }
