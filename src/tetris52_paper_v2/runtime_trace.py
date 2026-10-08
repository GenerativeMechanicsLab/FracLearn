"""Human-facing runtime trace summaries for Tetris-52 paper v2.

These helpers print compact key-value lines for progress logs. They are not
agent memory and should not be used as scientific feedback payloads.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .contracts import normalize_system_goal
from .goals import metric_value, objective_value, sort_by_goal


def _read_json(path: str | Path | None) -> dict[str, Any]:
    if not path or str(path) == "none":
        return {}
    p = Path(path)
    if not p.exists():
        return {}
    data = json.loads(p.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def _short(value: Any, limit: int = 180) -> str:
    text = " ".join(str(value or "").split())
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 3)].rstrip() + "..."


def _fmt_value(value: Any) -> str:
    if isinstance(value, float):
        return f"{value:.6g}"
    if value is None:
        return "none"
    text = str(value)
    return text if text else "none"


def _as_dict(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def _first_present(*values: Any) -> Any:
    for value in values:
        if value is not None:
            return value
    return None


def _recipe_from_round(round_dir: str | Path) -> dict[str, Any]:
    root = Path(round_dir)
    for name in ("agent_region_output.json", "agent_output.json"):
        data = _read_json(root / name)
        if data:
            return data
    return {}


def _regions_summary(recipe: dict[str, Any]) -> str:
    regions = recipe.get("regions")
    if not isinstance(regions, list):
        return "none"
    parts: list[str] = []
    for region in regions:
        if not isinstance(region, dict):
            continue
        name = region.get("name", "region")
        pattern = region.get("pattern", "unknown")
        budget = region.get("block_budget", "?")
        x_range = region.get("x_range", "?")
        y_range = region.get("y_range", "?")
        parts.append(f"{name}:{pattern}:budget{budget}@x{x_range}/y{y_range}")
    return _short("; ".join(parts), 260) if parts else "none"


def _dofs_summary(recipe: dict[str, Any]) -> str:
    dofs = recipe.get("design_dofs")
    if not isinstance(dofs, list):
        return "none"
    parts: list[str] = []
    for dof in dofs:
        if not isinstance(dof, dict):
            continue
        name = dof.get("name", "dof")
        parameter = dof.get("parameter", dof.get("field", "parameter"))
        values = dof.get("values", dof.get("range", dof.get("allowed_values", "?")))
        parts.append(f"{name}:{parameter}:{values}")
    return _short("; ".join(parts), 220) if parts else "none"


def geometry_gate_lines(*, round_dir: str | Path, gate_path: str | Path) -> list[str]:
    gate = _read_json(gate_path)
    recipe = _recipe_from_round(round_dir)
    compiled = _read_json(Path(round_dir) / "compiled_variants.json")
    family = compiled.get("family_metrics", {}) if isinstance(compiled.get("family_metrics"), dict) else {}
    requested = family.get("variant_count")
    if requested is None:
        plan = recipe.get("variant_generation_plan", {}) if isinstance(recipe.get("variant_generation_plan"), dict) else {}
        requested = plan.get("variant_count")
    return [
        "runtime_trace=geometry_gate",
        f"geometry_gate={gate.get('status', 'unknown')}",
        f"should_run_fem={str(bool(gate.get('should_run_fem'))).lower()}",
        f"valid_variants={_fmt_value(gate.get('valid_variant_count'))}",
        f"requested_variants={_fmt_value(requested)}",
        f"required_min_valid_variants={_fmt_value(gate.get('min_valid_variants'))}",
        f"agent_family={_short(recipe.get('family_name'), 120)}",
        f"mechanism={_short(recipe.get('mechanistic_hypothesis'), 220)}",
        f"regions={_regions_summary(recipe)}",
        f"dofs={_dofs_summary(recipe)}",
    ]


def _selected_designs(feedback: dict[str, Any]) -> list[dict[str, Any]]:
    selected = feedback.get("selected_designs", [])
    return selected if isinstance(selected, list) else []


def _selection_roles(selection: dict[str, Any]) -> list[str]:
    roles: list[str] = []
    for record in selection.get("selection_records", []) if isinstance(selection, dict) else []:
        if isinstance(record, dict) and record.get("role"):
            roles.append(str(record["role"]))
    return roles


def _key_fem_signal(design: dict[str, Any]) -> str:
    terms = _as_dict(design.get("score_terms"))
    metrics = _as_dict(design.get("metrics"))
    keys = [
        ("score", design.get("score")),
        ("crack", _first_present(terms.get("total_crack_surface"), terms.get("crack_surface_creation"))),
        ("work", terms.get("work_to_target_extension")),
        ("residual", terms.get("residual_load_capacity")),
        ("edge", terms.get("edge_artifact_score")),
        ("snap", _first_present(metrics.get("largest_snap_nm"), terms.get("largest_snap_nm"))),
    ]
    return ",".join(f"{name}={_fmt_value(value)}" for name, value in keys if value is not None) or "none"


def batch_lines(
    *,
    batch_id: str,
    selection_path: str | Path,
    feedback_path: str | Path,
    cycle_observation_path: str | Path | None = None,
) -> list[str]:
    selection = _read_json(selection_path)
    feedback = _read_json(feedback_path)
    goal = normalize_system_goal(feedback.get("system_goal"))
    designs = _selected_designs(feedback)
    ranked = sort_by_goal(designs, goal)
    best = ranked[0] if ranked else {}
    objective_values = [objective_value(row, goal) for row in designs]
    objective_values = [value for value in objective_values if value is not None]
    weak = None
    if objective_values and designs:
        ranked_worst = sorted(
            [row for row in designs if objective_value(row, goal) is not None],
            key=lambda row: objective_value(row, goal) or 0.0,
            reverse=not goal.maximize,
        )
        weak = ranked_worst[0] if ranked_worst else None
    observation = _read_json(cycle_observation_path)
    champion = observation.get("current_cycle_champion", {}) if isinstance(observation, dict) else {}
    selected_ids = selection.get("selected_variant_ids") or [row.get("variant_id") for row in designs]
    return [
        "runtime_trace=batch",
        f"batch={batch_id}",
        f"selected_roles={','.join(_selection_roles(selection)) or 'none'}",
        f"evaluated_variants={','.join(str(item) for item in selected_ids if item) or 'none'}",
        f"best_variant={best.get('variant_id', 'none')}",
        f"best_score={_fmt_value(best.get('score'))}",
        f"best_goal_metric={_fmt_value(metric_value(best, goal.primary_metric) if best else None)}",
        f"weak_variant={(weak or {}).get('variant_id', 'none')}",
        f"key_fem_signal={_key_fem_signal(best) if best else 'none'}",
        f"cycle_champion={(champion or {}).get('variant_id', 'none')}",
    ]


def _declared_change(memory: dict[str, Any], summary: dict[str, Any]) -> str:
    status = _as_dict(summary.get("learning_contract_status"))
    important_removed = _as_list(status.get("important_removed_features"))
    silent_warnings = _as_list(status.get("silent_ablation_warnings"))
    if status.get("should_block_fem") is True:
        return "contract_blocked_change"
    if important_removed or silent_warnings:
        return "explicit_ablation_or_warning"
    learning_state = _as_dict(memory.get("learning_state"))
    latest = _as_dict(learning_state.get("latest_design_experiment"))
    if not isinstance(latest, dict):
        return "unknown"
    perturb = _as_list(latest.get("perturb_features"))
    preserve = _as_list(latest.get("preserve_features"))
    if perturb:
        return "local_perturbation"
    if preserve:
        return "preserve"
    if _as_list(latest.get("ablation_tests")):
        return "future_ablation_planned"
    return "unknown"


def cycle_lines(*, cycle_summary_path: str | Path, campaign_memory_path: str | Path | None = None) -> list[str]:
    summary = _read_json(cycle_summary_path)
    memory = _read_json(campaign_memory_path)
    objective_summary = _as_dict(summary.get("objective_summary"))
    learning_state = _as_dict(memory.get("learning_state"))
    latest = _as_dict(learning_state.get("latest_design_experiment"))
    reflections = _as_list(memory.get("agent_reflections"))
    reflection = reflections[-1] if isinstance(reflections, list) and reflections else {}
    reflection = _as_dict(reflection)
    champion_preserved = summary.get("champion_features_preserved")
    if champion_preserved is None:
        champion_preserved = summary.get("champion_preserved_or_replayed")
    return [
        "runtime_trace=cycle",
        f"cycle={summary.get('cycle_id', 'unknown')}",
        f"best_design={summary.get('best_design_id', 'none')}",
        f"best_objective={_fmt_value(objective_summary.get('best'))}",
        f"improvement_over_previous_cycle={_fmt_value(objective_summary.get('improvement_over_previous_cycle'))}",
        f"improvement_status={_cycle_improvement_status(summary)}",
        f"champion_preserved={str(champion_preserved).lower() if champion_preserved is not None else 'unknown'}",
        f"declared_change={_declared_change(memory, summary)}",
        f"agent_interpretation={_short(reflection.get('reflection_summary'), 180)}",
        f"next_experiment={_short(latest.get('continue_or_revise_reason'), 180)}",
    ]


def _cycle_improvement_status(summary: dict[str, Any]) -> str:
    improvement = _as_dict(summary.get("objective_summary")).get("improvement_over_previous_cycle")
    if improvement is None:
        return "inconclusive"
    if not isinstance(improvement, (int, float)):
        return "inconclusive"
    if improvement > 0.01:
        return "improved"
    if improvement < -0.01:
        return "regressed"
    return "flat"


def campaign_lines(*, campaign_state_path: str | Path, campaign_memory_path: str | Path | None = None) -> list[str]:
    state = _read_json(campaign_state_path)
    memory = _read_json(campaign_memory_path)
    findings = _as_dict(memory.get("campaign_findings"))
    positives = _as_list(findings.get("positive_lessons"))
    negatives = _as_list(findings.get("negative_lessons"))
    return [
        "runtime_trace=campaign",
        f"campaign={state.get('campaign_id', 'unknown')}",
        f"mechanism_status={state.get('support_status', 'unknown')}",
        f"best_design={state.get('best_design', 'none')}",
        f"best_objective={_fmt_value(state.get('best_objective_value'))}",
        f"within_campaign_improvement_status={state.get('within_campaign_improvement_status', 'unknown')}",
        f"key_positive_lesson={_short(positives[0] if isinstance(positives, list) and positives else '', 180)}",
        f"key_negative_lesson={_short(negatives[0] if isinstance(negatives, list) and negatives else '', 180)}",
    ]


def _print_lines(lines: list[str]) -> int:
    for line in lines:
        print(line)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    gate = sub.add_parser("geometry-gate")
    gate.add_argument("--round-dir", required=True)
    gate.add_argument("--gate", required=True)
    gate.set_defaults(func=lambda args: _print_lines(geometry_gate_lines(round_dir=args.round_dir, gate_path=args.gate)))

    batch = sub.add_parser("batch")
    batch.add_argument("--batch-id", required=True)
    batch.add_argument("--selection", required=True)
    batch.add_argument("--feedback", required=True)
    batch.add_argument("--cycle-observation", default="none")
    batch.set_defaults(
        func=lambda args: _print_lines(
            batch_lines(
                batch_id=args.batch_id,
                selection_path=args.selection,
                feedback_path=args.feedback,
                cycle_observation_path=args.cycle_observation,
            )
        )
    )

    cycle = sub.add_parser("cycle")
    cycle.add_argument("--cycle-summary", required=True)
    cycle.add_argument("--campaign-memory", default="none")
    cycle.set_defaults(
        func=lambda args: _print_lines(
            cycle_lines(cycle_summary_path=args.cycle_summary, campaign_memory_path=args.campaign_memory)
        )
    )

    campaign = sub.add_parser("campaign")
    campaign.add_argument("--campaign-state", required=True)
    campaign.add_argument("--campaign-memory", default="none")
    campaign.set_defaults(
        func=lambda args: _print_lines(
            campaign_lines(campaign_state_path=args.campaign_state, campaign_memory_path=args.campaign_memory)
        )
    )

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
