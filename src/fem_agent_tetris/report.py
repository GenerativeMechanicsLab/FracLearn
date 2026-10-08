"""Markdown reports for the agent-only Tetris-52 protocol."""

from __future__ import annotations

import json
from typing import Any


def _json_block(obj: Any) -> str:
    return "```json\n" + json.dumps(obj, indent=2, sort_keys=True) + "\n```"


def _quote(text: Any) -> str:
    value = str(text or "").strip()
    return f"> {value}" if value else "> n/a"


def _list_items(values: Any) -> list[str]:
    if not isinstance(values, list):
        return []
    return [str(item) for item in values]


def _feedback_observations(feedback: dict[str, Any]) -> dict[str, Any]:
    observations = feedback.get("observations")
    return observations if isinstance(observations, dict) else feedback


def _feedback_summary(feedback: dict[str, Any]) -> dict[str, Any]:
    observations = _feedback_observations(feedback)
    summary = observations.get("summary", {})
    return summary if isinstance(summary, dict) else {}


def _feedback_rankings(feedback: dict[str, Any]) -> dict[str, Any]:
    observations = _feedback_observations(feedback)
    rankings = observations.get("rankings", {})
    return rankings if isinstance(rankings, dict) else {}


def _feedback_recipe_summary(feedback: dict[str, Any]) -> dict[str, Any]:
    recipe_summary = feedback.get("agent_recipe_summary")
    if isinstance(recipe_summary, dict):
        return recipe_summary
    observations = _feedback_observations(feedback)
    rounds = observations.get("rounds", [])
    if isinstance(rounds, list) and rounds and isinstance(rounds[-1], dict):
        return rounds[-1]
    return {}


def _feedback_agent_reflections(feedback: dict[str, Any]) -> list[dict[str, Any]]:
    reflections = feedback.get("agent_reflections")
    if isinstance(reflections, list):
        return [row for row in reflections if isinstance(row, dict)]
    legacy = feedback.get("fem_reflections")
    if isinstance(legacy, list):
        return [row for row in legacy if isinstance(row, dict)]
    return []


def _previous_evidence_summary(payload: dict[str, Any] | None) -> list[str]:
    if not payload:
        return []
    previous = payload.get("previous_round_evidence")
    prior = payload.get("prior_observation_context")
    if not previous and not prior:
        return []
    lines = ["## Prior Context Used By Agent", ""]
    if prior:
        lines.extend(
            [
                f"- neutral pre-knowledge mode: `{prior.get('knowledge_mode', 'unknown')}`",
                f"- comparison caveat: {prior.get('comparison_caveat', '')}",
                "",
            ]
        )
    if previous:
        feedback = previous.get("tetris_fem_feedback", {}) if isinstance(previous, dict) else {}
        recipe_summary = _feedback_recipe_summary(feedback) if isinstance(feedback, dict) else {}
        feedback_summary = _feedback_summary(feedback) if isinstance(feedback, dict) else {}
        reflection_record = previous.get("agent_fem_reflection", {}) if isinstance(previous, dict) else {}
        reflection = reflection_record.get("reflection", {}) if isinstance(reflection_record, dict) else {}
        lines.extend(
            [
                f"- previous FEM feedback file: `{previous.get('feedback_file', '')}`",
                f"- previous reflection file: `{previous.get('reflection_file', '')}`",
                f"- previous FEM feedback protocol: `{feedback.get('protocol', '') if isinstance(feedback, dict) else ''}`",
                f"- previous family: `{recipe_summary.get('family_name', '')}`",
                "",
            ]
        )
        if feedback_summary:
            lines.extend(
                [
                    "**Previous FEM evidence summary supplied to this round:**",
                    "",
                    f"- FEM batches/rounds: `{feedback_summary.get('batch_count', feedback_summary.get('round_count', ''))}`",
                    f"- evaluated designs: `{feedback_summary.get('selected_design_count', '')}`",
                    f"- archived source designs: `{feedback_summary.get('archived_source_design_count', '')}`",
                    f"- best score: `{feedback_summary.get('best_score', '')}`",
                    f"- worst score: `{feedback_summary.get('worst_score', '')}`",
                    "",
                ]
            )
        rankings = _feedback_rankings(feedback) if isinstance(feedback, dict) else {}
        best_rows = rankings.get("best_by_score", []) if isinstance(rankings, dict) else []
        if best_rows:
            lines.extend(["**Top prior FEM cases visible to the agent:**", ""])
            for row in best_rows[:3]:
                lines.append(
                    f"- `{row.get('variant_id', '')}` score `{row.get('score', '')}` "
                    f"from feedback batch `{row.get('source_feedback_index', '')}`"
                )
            lines.append("")
        memory_reflections = _feedback_agent_reflections(feedback) if isinstance(feedback, dict) else []
        if memory_reflections:
            lines.extend(["**Prior FEM reflections in rolling memory:**", ""])
            for row in memory_reflections[-4:]:
                lines.append(
                    f"- `{row.get('hypothesis_status', '')}`: "
                    f"{str(row.get('reflection_summary', ''))[:260]}"
                )
            lines.append("")
        summary = reflection.get("reflection_summary")
        if summary:
            lines.extend(["**Previous-round reflection summary supplied to this round:**", "", _quote(summary), ""])
        aggregate_reflections = reflection_record.get("reflections", []) if isinstance(reflection_record, dict) else []
        if aggregate_reflections:
            lines.extend(["**Previous FEM batch reflections supplied to this round:**", ""])
            for row in aggregate_reflections[:4]:
                lines.append(
                    f"- batch reflection `{row.get('source_reflection_index', '')}` "
                    f"status `{row.get('hypothesis_status', '')}`: {str(row.get('reflection_summary', ''))[:260]}"
                )
            lines.append("")
        updates = _list_items(reflection.get("next_round_updates"))
        avoids = _list_items(reflection.get("avoid_next_round"))
        for row in aggregate_reflections:
            updates.extend(_list_items(row.get("next_round_updates")))
            avoids.extend(_list_items(row.get("avoid_next_round")))
        if updates:
            lines.extend(["**Agent-supplied update directions from previous round:**", ""])
            lines.extend(f"- {item}" for item in updates)
            lines.append("")
        if avoids:
            lines.extend(["**Agent-supplied avoid directions from previous round:**", ""])
            lines.extend(f"- {item}" for item in avoids)
            lines.append("")
    return lines


def _agent_intent_sections(recipe: dict[str, Any], payload: dict[str, Any] | None) -> list[str]:
    lines = [
        "## Agent Mechanism And Design Intent",
        "",
        "This section separates the agent's physics hypothesis from the concrete geometry subspace that the harness compiled. The text is quoted from the agent JSON; it is not a hidden reasoning trace.",
        "",
        "### Mechanistic Hypothesis",
        "",
        _quote(recipe.get("mechanistic_hypothesis")),
        "",
    ]
    principles = _list_items(recipe.get("design_principles"))
    if principles:
        lines.extend(["### Design Principles", ""])
        lines.extend(f"- {item}" for item in principles)
        lines.append("")
    claims = recipe.get("mechanism_claims")
    if isinstance(claims, list) and claims:
        lines.extend(
            [
                "### Mechanism Claims",
                "",
                "| claim | required geometry | expected metric | falsification signal |",
                "|---|---|---|---|",
            ]
        )
        for claim in claims:
            if not isinstance(claim, dict):
                continue
            lines.append(
                f"| {claim.get('claim', '')} | {claim.get('geometry_feature_required', '')} | "
                f"{claim.get('fem_metric_expected_to_improve', '')} | {claim.get('falsification_signal', '')} |"
            )
        lines.append("")
    audit = recipe.get("champion_feature_audit")
    if isinstance(audit, dict):
        lines.extend(
            [
                "### Champion Feature Audit",
                "",
                f"- champion reference: `{audit.get('champion_reference', '')}`",
                f"- preserved features: `{audit.get('preserved_features', [])}`",
                f"- removed features: `{audit.get('removed_features', [])}`",
                f"- new features: `{audit.get('new_features', [])}`",
                f"- removed feature is ablation: `{audit.get('removed_feature_is_ablation', '')}`",
                "",
                _quote(audit.get("why_removal_is_allowed")),
                "",
            ]
        )
    change_summary = recipe.get("geometry_change_summary")
    if isinstance(change_summary, dict):
        lines.extend(
            [
                "### Geometry Change Summary",
                "",
                f"- preserved: `{change_summary.get('preserved', [])}`",
                f"- changed: `{change_summary.get('changed', [])}`",
                f"- removed: `{change_summary.get('removed', [])}`",
                "",
                _quote(change_summary.get("why_this_is_not_silent")),
                "",
            ]
        )
    experiment = recipe.get("next_experiment")
    if isinstance(experiment, dict):
        lines.extend(
            [
                "### Next Design Experiment Declared By Agent",
                "",
                f"- control design: {experiment.get('control_design', '')}",
                f"- perturbation: {experiment.get('perturbation', '')}",
                f"- ablation: {experiment.get('ablation', '')}",
                f"- success metric: {experiment.get('success_metric', '')}",
                f"- failure metric: {experiment.get('failure_metric', '')}",
                "",
            ]
        )
    if recipe.get("falsification_rule"):
        lines.extend(["### Falsification Rule", "", _quote(recipe.get("falsification_rule")), ""])
    if recipe.get("revision_level") or recipe.get("revision_reason") or recipe.get("what_changed"):
        lines.extend(["### Geometry Revision Metadata", ""])
        if recipe.get("revision_level"):
            lines.append(f"- revision level: `{recipe.get('revision_level')}`")
        if recipe.get("revision_reason"):
            lines.extend(["- revision reason:", _quote(recipe.get("revision_reason"))])
        changed = _list_items(recipe.get("what_changed"))
        if changed:
            lines.append("- what changed:")
            lines.extend(f"  - {item}" for item in changed)
        lines.append("")
    observations = _list_items(recipe.get("expected_observations"))
    if observations:
        lines.extend(["### Expected Observations", ""])
        lines.extend(f"- {item}" for item in observations)
        lines.append("")
    if payload and payload.get("previous_round_evidence"):
        lines.extend(["### What This Round Appears To Change", ""])
        previous = payload["previous_round_evidence"].get("tetris_fem_feedback", {})
        previous_recipe = _feedback_recipe_summary(previous) if isinstance(previous, dict) else {}
        lines.append(f"- previous family: `{previous_recipe.get('family_name', '')}`")
        lines.append(f"- current family: `{recipe.get('family_name', '')}`")
        prev_regions = previous_recipe.get("regions", []) if isinstance(previous_recipe, dict) else []
        prev_patterns = {item.get("name"): item.get("pattern") for item in prev_regions if isinstance(item, dict)}
        current_patterns = {item.get("name"): item.get("pattern") for item in recipe.get("regions", []) if isinstance(item, dict)}
        changed_patterns = [
            f"`{name}`: `{prev_patterns[name]}` -> `{pattern}`"
            for name, pattern in current_patterns.items()
            if name in prev_patterns and prev_patterns[name] != pattern
        ]
        if changed_patterns:
            lines.append("- changed region patterns: " + "; ".join(changed_patterns))
        prev_dofs = previous_recipe.get("design_dofs", []) if isinstance(previous_recipe, dict) else []
        prev_dof_names = {item.get("name") for item in prev_dofs if isinstance(item, dict)}
        current_dof_names = {item.get("name") for item in recipe.get("design_dofs", []) if isinstance(item, dict)}
        if prev_dof_names or current_dof_names:
            lines.append(f"- previous DOFs: `{sorted(prev_dof_names)}`")
            lines.append(f"- current DOFs: `{sorted(current_dof_names)}`")
        lines.append("")
    return lines


def tetris_round_report(
    *,
    run_id: str,
    round_index: int,
    recipe: dict[str, Any],
    expanded: dict[str, Any],
    feedback: dict[str, Any],
    reflection: dict[str, Any],
    figure_paths: dict[str, str],
    selected_ids: list[str],
    prompt_hash: str,
    payload: dict[str, Any] | None = None,
    proposal_diff: dict[str, Any] | None = None,
) -> str:
    family = feedback["family_metrics"]
    lines = [
        f"# Tetris-52 Agent Round `{run_id}` Round {round_index}",
        "",
        f"**Protocol:** `{expanded['protocol']}`",
        "",
        "**Stage note:** This report covers the agent proposal and deterministic geometry gate only. FEM is executed later only if the compiled Tetris subspace passes readiness checks.",
        "",
        *_previous_evidence_summary(payload),
        *_agent_intent_sections(recipe, payload),
        "## Fixed Guide",
        "",
        f"- prompt hash: `{prompt_hash}`",
        "- grid: `20 x 9`",
        "- phase-2 cells: `52`",
        "- tetromino blocks: `13`",
        "",
        "## Variant Summary",
        "",
        f"- variants requested: `{expanded['family_metrics']['variant_count']}`",
        f"- valid variants: `{expanded['family_metrics']['valid_variant_count']}`",
        f"- selected variants: `{', '.join(selected_ids) if selected_ids else 'none'}`",
        f"- mean interface proxy: `{family['mean_interface_edges_4nbr']:.3f}`",
        f"- mean cluster count: `{family['mean_cluster_count_4nbr']:.3f}`",
        f"- edge-warning count: `{family['edge_warning_count']}`",
        f"- wall-warning count: `{family['wall_warning_count']}`",
        f"- harness assessment: `{family['harness_assessment']['status']}`",
        "",
    ]
    if family["harness_assessment"]["reasons"]:
        lines += [
            "## Harness Assessment",
            "",
            "This is not a FEM score. It only says whether the agent-generated Tetris family is clean enough for the next stage.",
            "",
        ]
        for reason in family["harness_assessment"]["reasons"]:
            lines.append(f"- {reason}")
        lines.append("")
    if proposal_diff and proposal_diff.get("reference_available"):
        lines += [
            "## Proposal-vs-Memory Diff",
            "",
            "This deterministic harness check compares the new recipe against the campaign/global reference recipe visible in memory. It is not a FEM score.",
            "",
            f"- reference source run: `{proposal_diff.get('reference_source_run', '')}`",
            f"- reference family: `{proposal_diff.get('reference_family_name', '')}`",
            f"- current family: `{proposal_diff.get('current_family_name', '')}`",
            f"- readiness effect: `{proposal_diff.get('readiness_effect', '')}`",
            f"- important removed features: `{proposal_diff.get('important_removed_features', [])}`",
            f"- undeclared removed features: `{proposal_diff.get('undeclared_removed_features', [])}`",
            f"- changed region patterns: `{proposal_diff.get('changed_region_patterns', [])}`",
            f"- possible pattern replacements: `{proposal_diff.get('possible_pattern_replacements', [])}`",
            "",
        ]
        warnings = proposal_diff.get("silent_ablation_warnings", [])
        if warnings:
            lines.extend(["**Silent ablation warnings:**", ""])
            lines.extend(f"- {item}" for item in warnings)
            lines.append("")
        lines.extend(["Full proposal diff:", "", _json_block(proposal_diff), ""])
    contract_eval = feedback.get("learning_contract_evaluation") if isinstance(feedback, dict) else None
    if isinstance(contract_eval, dict) and contract_eval:
        lines += [
            "## Learning Contract Check",
            "",
            f"- verdict: `{contract_eval.get('verdict')}`",
            f"- blocks FEM by default: `{contract_eval.get('should_block_fem')}`",
            "",
        ]
        for reason in contract_eval.get("reasons", []):
            lines.append(f"- {reason}")
        lines.append("")
    revision_history = payload.get("geometry_revision_history") if isinstance(payload, dict) else None
    if isinstance(revision_history, list) and revision_history:
        lines += [
            "## Geometry Revision Loop",
            "",
            "The harness asked the agent to revise the region geometry because the first proposal compiled too few valid variants. This is pre-FEM construction feedback only.",
            "",
            "| revision | before valid | after valid | level | accepted | reason |",
            "|---:|---:|---:|---|---|---|",
        ]
        for item in revision_history:
            lines.append(
                f"| {item.get('revision_index')} | {item.get('before_valid_variants')} | "
                f"{item.get('after_valid_variants')} | `{item.get('revision_level', '')}` | "
                f"`{item.get('accepted', True)}` | {item.get('revision_reason', '')} "
                f"{item.get('rejection_reason', '')} |"
            )
        lines.append("")
    schema_repair_history = payload.get("schema_repair_history") if isinstance(payload, dict) else None
    if isinstance(schema_repair_history, list) and schema_repair_history:
        lines += [
            "## Schema Repair Loop",
            "",
            "The agent was asked to repair executable JSON validation errors while preserving the intended mechanism and geometry. This is a contract repair, not a new design round.",
            "",
            "| context | repair | before errors | after errors |",
            "|---|---:|---|---|",
        ]
        for item in schema_repair_history:
            lines.append(
                f"| `{item.get('context', '')}` | {item.get('repair_index')} | "
                f"`{item.get('before_errors', [])}` | `{item.get('after_errors', [])}` |"
            )
        lines.append("")
    if "family_montage" in figure_paths:
        lines += ["## Family Montage", "", f"![Family montage]({figure_paths['family_montage']})", ""]
    if "regions" in recipe:
        lines += [
            "## Agent-Declared Design Subspace",
            "",
            "### Agent-Declared Regions",
            "",
            "| region | pattern | blocks | x range | y range | purpose | spacing | allowed shapes |",
            "|---|---|---:|---|---|---|---|---|",
        ]
        for region in recipe["regions"]:
            lines.append(
                f"| `{region['name']}` | `{region['pattern']}` | {region['block_budget']} | "
                f"`{region['x_range']}` | `{region['y_range']}` | {region.get('purpose', '')} | "
                f"{region.get('spacing_preference', '')} | `{region['allowed_shapes']}` |"
            )
        lines += [
            "",
            "### Design DOFs",
            "",
            "| DOF | parameter | regions | values | purpose |",
            "|---|---|---|---|---|",
        ]
        for dof in recipe.get("design_dofs", []):
            lines.append(
                f"| `{dof.get('name', '')}` | `{dof.get('parameter', '')}` | "
                f"`{dof.get('region_names', [])}` | `{dof.get('values', [])}` | {dof.get('purpose', '')} |"
            )
        allocation = expanded["variants"][0].get("region_allocation") if expanded.get("variants") else None
        if allocation:
            lines += [
                "",
                "## Harness Region Allocation",
                "",
                "| region | requested blocks | placed blocks | pattern |",
                "|---|---:|---:|---|",
            ]
            for item in allocation:
                lines.append(
                    f"| `{item['region']}` | {item['requested_blocks']} | {item['placed_blocks']} | `{item['pattern']}` |"
                )
        lines.append("")
    lines += [
        "## Selected Variant Metrics",
        "",
        "| variant | valid | clusters | interface | edge cells | centerline | hamming min | wall warning |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    by_id = {m["variant_id"]: m for m in feedback["variant_metrics"]}
    for vid in selected_ids:
        item = by_id[vid]
        lines.append(
            f"| `{vid}` | {item['valid']} | {item['phase2_cluster_count_4nbr']} | "
            f"{item['interface_edges_4nbr']} | {item['edge_phase2_count']} | "
            f"{item['centerline_phase2_count']} | {item['min_hamming_to_other']} | "
            f"{item['continuous_wall_warning']} |"
        )
    invalid = feedback.get("invalid_variant_diagnostics", {})
    invalid_variants = invalid.get("invalid_variants", []) if isinstance(invalid, dict) else []
    if invalid_variants:
        lines += [
            "",
            "## Invalid Variant Diagnostics",
            "",
            "These are harness compile failures, not FEM failures. The harness did not repair them.",
            "",
            "| variant | phase-2 cells | recurring errors | DOF state |",
            "|---|---:|---|---|",
        ]
        for item in invalid_variants:
            errors = "; ".join(item.get("validation_errors", []))
            lines.append(
                f"| `{item['variant_id']}` | {item.get('phase2_count', '?')} | "
                f"{errors} | `{json.dumps(item.get('dof_state', {}), sort_keys=True)}` |"
            )
        lines += [
            "",
            "**Recurring overlap pairs:**",
            "",
            _json_block(invalid.get("recurring_overlap_pairs", {})),
            "",
            "**DOF value failure counts:**",
            "",
            _json_block(invalid.get("dof_value_failure_counts", {})),
            "",
        ]
    lines += [
        "",
        "## Agent Recipe JSON",
        "",
        _json_block(recipe),
        "",
        "## Geometry Mock Feedback",
        "",
        _json_block(feedback),
        "",
        "## Agent Reflection",
        "",
        f"> {reflection['reflection_summary']}",
        "",
        _json_block(reflection),
        "",
    ]
    return "\n".join(lines)


def agent_info_flow_markdown(
    *,
    run_id: str,
    round_index: int,
    system_prompt: str,
    payload: dict[str, Any],
    recipe: dict[str, Any],
    expanded: dict[str, Any],
    feedback: dict[str, Any],
    reflection: dict[str, Any],
    selected_ids: list[str],
    prompt_hash: str,
    proposal_diff: dict[str, Any] | None = None,
) -> str:
    return "\n".join(
        [
            f"# Agent Info Flow: `{run_id}` Round {round_index}",
            "",
            "## Fixed System Prompt",
            "",
            f"hash: `{prompt_hash}`",
            "",
            "```text",
            system_prompt,
            "```",
            "",
            "## User Payload Seen By Agent",
            "",
            _json_block(payload),
            "",
            "## Agent Proposal Output",
            "",
            _json_block(recipe),
            "",
            "## Harness Compilation",
            "",
            _json_block(
                {
                    "protocol": expanded["protocol"],
                    "family_metrics": expanded["family_metrics"],
                    "selected_variant_ids": selected_ids,
                    "geometry_revision_history": payload.get("geometry_revision_history", []),
                    "schema_repair_history": payload.get("schema_repair_history", []),
                    "proposal_memory_diff": proposal_diff or {},
                    "learning_contract_evaluation": feedback.get("learning_contract_evaluation", {}),
                }
            ),
            "",
            "## Geometry Feedback Given To Reflection Agent",
            "",
            _json_block(feedback),
            "",
            "## Agent Reflection Output",
            "",
            _json_block(reflection),
            "",
        ]
    )
