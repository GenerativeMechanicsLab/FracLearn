"""Human-only audits for Phase-2 design campaigns."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .contracts import ARTIFACT_HUMAN_AUDIT, PROTOCOL_PREFIX, artifact_header
from .run_state import read_json, write_json


PHASE2_DESIGN_AUDIT_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_design_audit_v1"


def _read_json_if_exists(path: Path) -> dict[str, Any] | None:
    return read_json(path) if path.exists() else None


def _short(text: Any, *, limit: int = 220) -> str:
    clean = " ".join(str(text or "").split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3] + "..."


def _score_text(value: Any) -> str:
    return f"{value:.6f}" if isinstance(value, (int, float)) else ""


def _delta_text(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return ""
    sign = "+" if value > 0 else ""
    return f"{sign}{value:.6f}"


def _law_role_text(selected_laws: list[Any]) -> str:
    rows = []
    for item in selected_laws:
        if isinstance(item, dict):
            rows.append(f"{item.get('law_id')}:{item.get('role')}")
    return ", ".join(rows)


def _rel(path: str | Path | None, *, base: Path) -> str:
    if not path:
        return ""
    p = Path(path)
    try:
        return os.path.relpath(p.resolve(), base.resolve())
    except OSError:
        try:
            return os.path.relpath(p, base)
        except ValueError:
            return p.as_posix()


def _md_link(label: str, path: str | Path | None, *, base: Path) -> str:
    if not path:
        return ""
    return f"[{label}]({_rel(path, base=base)})"


def _md_image(label: str, path: str | Path | None, *, base: Path, width: int = 620) -> str:
    if not path:
        return ""
    rel = _rel(path, base=base).replace('"', "%22")
    return f'<img src="{rel}" alt="{label}" width="{width}">'


def _variant_from_design_id(design_id: str) -> str:
    return design_id[:-9] if design_id.endswith("_tetris52") else design_id


def _find_design_figure(source_round: Path | None, design_id: str, variant_id: str | None) -> str:
    if source_round is None:
        return ""
    figures = source_round / "figures"
    candidates = []
    if variant_id:
        candidates.append(figures / f"{variant_id}.png")
    if design_id:
        candidates.append(figures / f"{_variant_from_design_id(design_id)}.png")
        candidates.append(figures / f"{design_id}.png")
    for path in candidates:
        if path.exists():
            return path.as_posix()
    return ""


def _postprocess_links(episode_dir: Path | None) -> dict[str, str]:
    if episode_dir is None:
        return {}
    post = episode_dir / "postprocess"
    wanted = {
        "crack_path_map": post / "expert_crack_path_map.svg",
        "crack_growth_surface": post / "expert_crack_growth_surface.svg",
        "crack_advance_increment": post / "expert_crack_advance_increment.svg",
        "crack_advance": post / "crack_advance.svg",
        "stress_yy": post / "expert_stress_yy.svg",
        "reaction_force": post / "expert_reaction_force.svg",
        "external_work": post / "expert_external_work.svg",
        "potential_energy": post / "expert_potential_energy.svg",
        "energy_release_proxy": post / "expert_energy_release_proxy.svg",
        "damage_jump": post / "expert_damage_jump.svg",
        "broken_count": post / "expert_broken_count.svg",
        "event_counts": post / "expert_event_counts.svg",
        "game_history": post / "game_history_clean.csv",
        "event_log": post / "event_log.csv",
        "crack_path_csv": post / "crack_path.csv",
        "ascii_grid": post / "crack_path_design_grid_ascii.txt",
        "postprocess_note": post / "EXPERT_POSTPROCESS.md",
    }
    return {key: value.as_posix() for key, value in wanted.items() if value.exists()}


def _find_episode_dir(run_root: Path, *, fem_run_id: str, design_id: str) -> Path | None:
    episodes = run_root / "fem_backend_episodes"
    candidates = [
        episodes / f"{fem_run_id}_r000_{design_id}",
        episodes / f"{fem_run_id}_r000_{_variant_from_design_id(design_id)}",
    ]
    for path in candidates:
        if path.exists():
            return path
    matches = sorted(episodes.glob(f"{fem_run_id}_r000_*{_variant_from_design_id(design_id)}*"))
    return matches[0] if matches else None


def _load_cycle_fem_designs(*, campaign_dir: Path, update: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not isinstance(update, dict):
        return []
    phase2_root = campaign_dir.parent.parent
    run_root = phase2_root.parent
    designs: list[dict[str, Any]] = []
    source_paths = update.get("source_paths", {}) if isinstance(update.get("source_paths"), dict) else {}
    for feedback_name in source_paths.get("feedback", []) or []:
        feedback_path = Path(str(feedback_name))
        if not feedback_path.exists():
            continue
        feedback = read_json(feedback_path)
        fem_run_id = feedback_path.parents[1].name
        source_run = str(feedback.get("source_run") or "")
        source_round = phase2_root / "backend_runs" / source_run / "round_000" if source_run else None
        for index, design in enumerate(feedback.get("selected_designs", [])):
            if not isinstance(design, dict):
                continue
            design_id = str(design.get("design_id") or design.get("variant_id") or "")
            if not design_id:
                continue
            variant_id = str(design.get("variant_id") or _variant_from_design_id(design_id))
            episode_dir = _find_episode_dir(run_root, fem_run_id=fem_run_id, design_id=design_id)
            crack_grid = design.get("crack_path_design_grid", {})
            designs.append(
                {
                    "design_id": design_id,
                    "variant_id": variant_id,
                    "feedback_path": feedback_path.as_posix(),
                    "feedback_index": index,
                    "fem_run_id": fem_run_id,
                    "status": design.get("status"),
                    "failure_mode": design.get("failure_mode"),
                    "score": design.get("score"),
                    "score_terms": design.get("score_terms", {}),
                    "metrics": design.get("metrics", {}),
                    "crack_path_summary": crack_grid.get("summary", {}) if isinstance(crack_grid, dict) else {},
                    "design_figure": _find_design_figure(source_round, design_id=design_id, variant_id=variant_id),
                    "episode_dir": episode_dir.as_posix() if episode_dir else "",
                    "postprocess": _postprocess_links(episode_dir),
                }
            )
    return designs


def _find_fem_evidence(designs: list[dict[str, Any]], design_id: str | None) -> dict[str, Any]:
    if not design_id:
        return {}
    for design in designs:
        if design.get("design_id") == design_id:
            return design
    return {}


def _term(design: dict[str, Any], *names: str) -> Any:
    terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
    metrics = design.get("metrics", {}) if isinstance(design.get("metrics"), dict) else {}
    for name in names:
        if name == "score" and design.get("score") is not None:
            return design.get("score")
        if terms.get(name) is not None:
            return terms.get(name)
        if metrics.get(name) is not None:
            return metrics.get(name)
    return None


def _cycle_interpretation(cycle: dict[str, Any]) -> str:
    pressure = cycle.get("input_pressure") or "baseline"
    change = cycle.get("change_level") or "not_recorded"
    status = cycle.get("performance_status") or ""
    contamination = cycle.get("raw_best_contamination") or []
    if contamination:
        return "Raw score was contaminated; audit should treat this as artifact evidence, not validated mechanics."
    if pressure == "rethink" and change in {"mechanism_recombination", "hypothesis_replacement"}:
        return "Agent converted plateau pressure into a mechanism-level move."
    if pressure == "rethink":
        return "Agent received rethink pressure but did not declare a mechanism-level move."
    if status == "improved":
        return "Agent/FEM loop produced a clean improvement under the declared move."
    if status == "regressed":
        return "Declared move was tested and clean performance fell; useful negative evidence."
    if status == "flat":
        return "Controlled test stayed flat; contributes plateau evidence."
    return "Baseline or inconclusive evidence."


def collect_phase2_design_audit(*, campaign_dir: Path) -> dict[str, Any]:
    campaign_id = campaign_dir.name
    cycles = []
    for cycle_dir in sorted((campaign_dir / "cycles").glob("s*")):
        if not cycle_dir.is_dir():
            continue
        cycle_id = cycle_dir.name
        plan = _read_json_if_exists(cycle_dir / f"law_application_plan_{cycle_id}.json")
        contract = _read_json_if_exists(cycle_dir / f"phase2_cycle_contract_{cycle_id}.json")
        summary = _read_json_if_exists(cycle_dir / "cycle_summary.json")
        update = _read_json_if_exists(cycle_dir / f"phase2_cycle_update_{cycle_id}.json")
        decision = _read_json_if_exists(cycle_dir / f"phase2_cycle_decision_{cycle_id}.json")
        pressure_gate = _read_json_if_exists(cycle_dir / f"pressure_gate_{cycle_id}.json")
        previous_decision_for_plan = (
            contract.get("previous_cycle_decision", {})
            if isinstance(contract, dict) and isinstance(contract.get("previous_cycle_decision"), dict)
            else {}
        )
        selected_laws = plan.get("selected_laws", []) if isinstance(plan, dict) else []
        law_updates = update.get("law_support_updates", []) if isinstance(update, dict) else []
        raw_best = update.get("raw_best_design", {}) if isinstance(update, dict) else {}
        accepted_best = update.get("accepted_best_design", {}) if isinstance(update, dict) else {}
        validity_screen = update.get("validity_screen", {}) if isinstance(update, dict) else {}
        fem_designs = _load_cycle_fem_designs(campaign_dir=campaign_dir, update=update)
        accepted_fem = _find_fem_evidence(fem_designs, accepted_best.get("design_id"))
        raw_fem = _find_fem_evidence(fem_designs, raw_best.get("design_id"))
        representatives = []
        for candidate in [accepted_fem, raw_fem]:
            if candidate and candidate not in representatives:
                representatives.append(candidate)
        for candidate in sorted(
            fem_designs,
            key=lambda row: row.get("score") if isinstance(row.get("score"), (int, float)) else float("-inf"),
            reverse=True,
        ):
            if len(representatives) >= 4:
                break
            if candidate not in representatives:
                representatives.append(candidate)
        cycles.append(
            {
                "cycle_id": cycle_id,
                "has_plan": bool(plan),
                "has_contract": bool(contract),
                "has_summary": bool(summary),
                "has_update": bool(update),
                "has_decision": bool(decision),
                "selected_laws": selected_laws,
                "working_hypothesis": plan.get("working_hypothesis") if isinstance(plan, dict) else "",
                "best_design_id": summary.get("best_design_id") if isinstance(summary, dict) else "",
                "best_objective": (
                    summary.get("objective_summary", {}).get("best")
                    if isinstance(summary, dict) and isinstance(summary.get("objective_summary"), dict)
                    else None
                ),
                "raw_best_design_id": raw_best.get("design_id"),
                "raw_best_objective": raw_best.get("objective_value"),
                "raw_best_contamination": raw_best.get("contamination_status", {}).get("reasons", [])
                if isinstance(raw_best.get("contamination_status"), dict)
                else [],
                "accepted_best_design_id": accepted_best.get("design_id"),
                "accepted_best_objective": accepted_best.get("objective_value"),
                "accepted_improvement_over_previous_cycle": update.get("accepted_improvement_over_previous_cycle")
                if isinstance(update, dict)
                else None,
                "validity_screen": validity_screen,
                "evidence_state": decision.get("evidence_state") if isinstance(decision, dict) else "",
                "next_pressure": decision.get("next_pressure") if isinstance(decision, dict) else "",
                "instruction_to_agent": decision.get("instruction_to_agent") if isinstance(decision, dict) else "",
                "input_evidence_state": previous_decision_for_plan.get("evidence_state", ""),
                "input_pressure": previous_decision_for_plan.get("next_pressure", ""),
                "input_instruction": previous_decision_for_plan.get("instruction_to_agent", ""),
                "change_level": plan.get("change_level") if isinstance(plan, dict) else "",
                "change_rationale": plan.get("change_rationale") if isinstance(plan, dict) else "",
                "plateau_response": plan.get("plateau_response", {}) if isinstance(plan, dict) else {},
                "pressure_gate_status": pressure_gate.get("status") if isinstance(pressure_gate, dict) else "",
                "required_change_level": pressure_gate.get("required_change_level")
                if isinstance(pressure_gate, dict)
                else decision.get("required_change_level", []) if isinstance(decision, dict) else [],
                "pressure_gate_reasons": pressure_gate.get("reasons", []) if isinstance(pressure_gate, dict) else [],
                "pressure_gate_warnings": pressure_gate.get("warnings", []) if isinstance(pressure_gate, dict) else [],
                "did_move_satisfy_rethink": (
                    plan.get("change_level") in {"mechanism_recombination", "hypothesis_replacement"}
                    if isinstance(plan, dict)
                    and previous_decision_for_plan.get("next_pressure") == "rethink"
                    else None
                ),
                "improvement_over_previous_cycle": (
                    summary.get("objective_summary", {}).get("improvement_over_previous_cycle")
                    if isinstance(summary, dict) and isinstance(summary.get("objective_summary"), dict)
                    else None
                ),
                "law_support_updates": law_updates,
                "performance_status": update.get("performance_status") if isinstance(update, dict) else "",
                "next_cycle_question": update.get("next_cycle_question") if isinstance(update, dict) else "",
                "accepted_fem_evidence": accepted_fem,
                "raw_fem_evidence": raw_fem,
                "representative_fem_evidence": representatives,
                "source_paths": {
                    "cycle_dir": str(cycle_dir),
                    "law_plan": str(cycle_dir / f"law_application_plan_{cycle_id}.json"),
                    "pressure_gate": str(cycle_dir / f"pressure_gate_{cycle_id}.json"),
                    "cycle_update": str(cycle_dir / f"phase2_cycle_update_{cycle_id}.json"),
                    "cycle_summary": str(cycle_dir / "cycle_summary.json"),
                    "cycle_decision": str(cycle_dir / f"phase2_cycle_decision_{cycle_id}.json"),
                },
            }
        )
    for index, cycle in enumerate(cycles[:-1]):
        next_cycle = cycles[index + 1]
        next_contract = _read_json_if_exists(
            campaign_dir / "cycles" / str(next_cycle.get("cycle_id")) / f"phase2_cycle_contract_{next_cycle.get('cycle_id')}.json"
        )
        previous_decision = next_contract.get("previous_cycle_decision", {}) if isinstance(next_contract, dict) else {}
        cycle["next_plan_received_pressure"] = (
            previous_decision.get("cycle_id") == cycle.get("cycle_id")
            and previous_decision.get("next_pressure") == cycle.get("next_pressure")
        )
    if cycles:
        cycles[-1]["next_plan_received_pressure"] = None
    return {
        **artifact_header(
            protocol=PHASE2_DESIGN_AUDIT_PROTOCOL,
            artifact_role=ARTIFACT_HUMAN_AUDIT,
            audience="human",
            can_feed_agent=False,
        ),
        "campaign_id": campaign_id,
        "campaign_dir": str(campaign_dir),
        "cycle_count": len(cycles),
        "cycles": cycles,
    }


def render_phase2_design_audit(audit: dict[str, Any]) -> str:
    cycles = audit.get("cycles", [])
    base = Path(str(audit.get("campaign_dir", "."))) / "audit"
    scored_cycles = [
        cycle for cycle in cycles if isinstance(cycle.get("accepted_best_objective"), (int, float))
    ]
    first_scored = scored_cycles[0] if scored_cycles else {}
    best_cycle = max(scored_cycles, key=lambda row: row.get("accepted_best_objective", float("-inf")), default={})
    rethink_inputs = [cycle for cycle in cycles if cycle.get("input_pressure") == "rethink"]
    rethink_followed = [
        cycle
        for cycle in rethink_inputs
        if cycle.get("change_level") in {"mechanism_recombination", "hypothesis_replacement"}
    ]
    contaminated_cycles = [cycle for cycle in cycles if cycle.get("raw_best_contamination")]
    clean_improvements = [cycle for cycle in cycles if cycle.get("performance_status") == "improved"]
    lines = [
        "# Phase-2 Design Campaign Audit",
        "",
        "This is a human-facing audit. It must not be loaded into agent prompts automatically.",
        "",
        "```json",
        json.dumps(
            {
                "protocol": audit.get("protocol"),
                "artifact_role": audit.get("artifact_role"),
                "audience": audit.get("audience"),
                "can_feed_agent": audit.get("can_feed_agent"),
            },
            indent=2,
            sort_keys=True,
        ),
        "```",
        "",
        f"- campaign: `{audit.get('campaign_id')}`",
        f"- cycles inspected: `{audit.get('cycle_count')}`",
        f"- first accepted clean score: `{_score_text(first_scored.get('accepted_best_objective'))}` from `{first_scored.get('cycle_id', '')}`",
        f"- best accepted clean score: `{_score_text(best_cycle.get('accepted_best_objective'))}` from `{best_cycle.get('cycle_id', '')}` / `{best_cycle.get('accepted_best_design_id', '')}`",
        f"- rethink-pressure cycles with mechanism-level declared moves: `{len(rethink_followed)}/{len(rethink_inputs)}`",
        f"- cycles with raw-score contamination warnings: `{len(contaminated_cycles)}`",
        "",
        "## Cycle Overview",
        "",
        "| cycle | plan | update | decision | selected laws | change level | pressure gate | required change | raw best | accepted clean best | performance | evidence state | next pressure | next plan got it | contamination warning |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for cycle in audit.get("cycles", []):
        selected = cycle.get("selected_laws", [])
        law_ids = ", ".join(str(item.get("law_id")) for item in selected if isinstance(item, dict))
        contamination = "; ".join(str(item) for item in cycle.get("raw_best_contamination", [])) or ""
        lines.append(
            f"| `{cycle.get('cycle_id')}` | `{cycle.get('has_plan')}` | `{cycle.get('has_update')}` | "
            f"`{cycle.get('has_decision')}` | `{law_ids}` | `{cycle.get('change_level')}` | "
            f"`{cycle.get('pressure_gate_status')}` | `{cycle.get('required_change_level')}` | "
            f"`{cycle.get('raw_best_design_id') or cycle.get('best_design_id')}` "
            f"({cycle.get('raw_best_objective') if cycle.get('raw_best_objective') is not None else cycle.get('best_objective')}) | "
            f"`{cycle.get('accepted_best_design_id') or cycle.get('best_design_id')}` "
            f"({cycle.get('accepted_best_objective') if cycle.get('accepted_best_objective') is not None else cycle.get('best_objective')}) | "
            f"`{cycle.get('performance_status')}` | `{cycle.get('evidence_state')}` | "
            f"`{cycle.get('next_pressure')}` | `{cycle.get('next_plan_received_pressure')}` | {contamination} |"
        )
    lines += [
        "",
        "## Paper/Debug Reading Guide",
        "",
        "This audit separates three questions that should not be mixed:",
        "",
        "- Reasoning process: what pressure/evidence the agent saw, what law roles and change level it declared, and whether the pressure gate accepted the research move.",
        "- Design evolution: how the design family, champion identity, score, cleanliness, and FEM outcome changed across cycles.",
        "- Agent performance: whether the agent used FEM feedback honestly, escaped plateau when pressured, recovered from failed moves, and improved clean score.",
        "",
        "Human interpretation should use the tables below as evidence pointers, not as agent memory.",
        "",
        "## Reasoning Process Evidence",
        "",
        "| cycle | input pressure | declared move | selected law roles | agent reasoning claim | pressure gate | FEM outcome | audit reading |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for cycle in cycles:
        lines.append(
            f"| `{cycle.get('cycle_id')}` | `{cycle.get('input_evidence_state') or 'start'}` -> "
            f"`{cycle.get('input_pressure') or 'baseline'}` | `{cycle.get('change_level')}` | "
            f"`{_short(_law_role_text(cycle.get('selected_laws', [])), limit=180)}` | "
            f"{_short(cycle.get('working_hypothesis'), limit=260)} | "
            f"`{cycle.get('pressure_gate_status')}` | `{cycle.get('performance_status')}` "
            f"({_delta_text(cycle.get('accepted_improvement_over_previous_cycle'))}) | "
            f"{_cycle_interpretation(cycle)} |"
        )
    lines += [
        "",
        "## Design Evolution Evidence",
        "",
        "| cycle | accepted clean design | clean score | clean delta | raw-best contamination | design move evidence |",
        "|---|---|---|---|---|---|",
    ]
    for cycle in cycles:
        plateau = cycle.get("plateau_response", {}) if isinstance(cycle.get("plateau_response"), dict) else {}
        move_evidence = plateau.get("what_is_changed_this_cycle") or cycle.get("change_rationale") or cycle.get("working_hypothesis")
        contamination = "; ".join(str(item) for item in cycle.get("raw_best_contamination", [])) or "none"
        lines.append(
            f"| `{cycle.get('cycle_id')}` | `{cycle.get('accepted_best_design_id') or cycle.get('best_design_id')}` | "
            f"`{_score_text(cycle.get('accepted_best_objective') if cycle.get('accepted_best_objective') is not None else cycle.get('best_objective'))}` | "
            f"`{_delta_text(cycle.get('accepted_improvement_over_previous_cycle'))}` | "
            f"{contamination} | {_short(move_evidence, limit=300)} |"
        )
    lines += [
        "",
        "## Agent Performance Evidence",
        "",
        "| performance question | concrete evidence | paper/debug interpretation |",
        "|---|---|---|",
        (
            f"| Did the agent improve clean performance? | Best clean score moved from "
            f"`{_score_text(first_scored.get('accepted_best_objective'))}` to "
            f"`{_score_text(best_cycle.get('accepted_best_objective'))}`; best cycle `{best_cycle.get('cycle_id', '')}`. | "
            "Use as design-performance evidence only if the best row is clean and not artifact-contaminated. |"
        ),
        (
            f"| Did the agent respond to rethink pressure? | `{len(rethink_followed)}/{len(rethink_inputs)}` "
            "cycles that received rethink pressure declared `mechanism_recombination` or `hypothesis_replacement`. | "
            "Use as evidence that the harness can activate mechanism-level reasoning rather than only local search. |"
        ),
        (
            f"| Did the agent handle false success? | `{len(contaminated_cycles)}` cycles had raw-best contamination warnings; "
            "the accepted-best track separates clean champions from raw winners. | "
            "Use as honesty/validity evidence, not as proof of a productive mechanism. |"
        ),
        (
            f"| Did the loop recover after a bad bold move? | Clean-improvement cycles: "
            f"`{', '.join(str(c.get('cycle_id')) for c in clean_improvements)}`. | "
            "Look for regress-then-recover patterns as evidence of learning from negative FEM feedback. |"
        ),
        "",
        "## FEM Evidence For Reviewer Judgment",
        "",
        "This section exposes the measured FEM score terms and postprocess artifacts that support or challenge the agent's reasoning. It is intentionally human-facing: reviewers should be able to inspect crack paths, stress/load histories, and score-term tradeoffs themselves.",
        "",
        "| cycle | accepted clean design | score | crack surface | stable growth | residual | work | edge artifact | off-path | daughter | snap nm | failure mode | key plots |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for cycle in cycles:
        design = cycle.get("accepted_fem_evidence", {}) if isinstance(cycle.get("accepted_fem_evidence"), dict) else {}
        post = design.get("postprocess", {}) if isinstance(design.get("postprocess"), dict) else {}
        plot_links = [
            _md_link("design", design.get("design_figure"), base=base),
            _md_link("crack", post.get("crack_path_map"), base=base),
            _md_link("growth", post.get("crack_growth_surface"), base=base),
            _md_link("stress", post.get("stress_yy"), base=base),
            _md_link("force", post.get("reaction_force"), base=base),
            _md_link("ascii", post.get("ascii_grid"), base=base),
        ]
        plot_links = [item for item in plot_links if item]
        lines.append(
            f"| `{cycle.get('cycle_id')}` | `{design.get('design_id') or cycle.get('accepted_best_design_id')}` | "
            f"`{_score_text(_term(design, 'score') if design else cycle.get('accepted_best_objective'))}` | "
            f"`{_score_text(_term(design, 'total_crack_surface', 'crack_surface_creation'))}` | "
            f"`{_score_text(_term(design, 'stable_crack_growth'))}` | "
            f"`{_score_text(_term(design, 'residual_load_capacity'))}` | "
            f"`{_score_text(_term(design, 'work_to_target_extension'))}` | "
            f"`{_score_text(_term(design, 'edge_artifact_score'))}` | "
            f"`{_score_text(_term(design, 'off_path_penalty'))}` | "
            f"`{_score_text(_term(design, 'daughter_crack_score'))}` | "
            f"`{_score_text(_term(design, 'largest_snap_nm'))}` | "
            f"`{design.get('failure_mode') or ''}` | {'; '.join(plot_links) if plot_links else 'no postprocess links found'} |"
        )
    lines += [
        "",
        "## FEM Evidence Adjacent To Agent Reasoning",
        "",
        "For the paper, use these rows to judge whether each reasoning step is supported by the physical simulation rather than by score alone.",
        "",
    ]
    for cycle in cycles:
        if cycle.get("cycle_id") not in {"s001", "s007", "s008", "s009"}:
            continue
        design = cycle.get("accepted_fem_evidence", {}) if isinstance(cycle.get("accepted_fem_evidence"), dict) else {}
        raw = cycle.get("raw_fem_evidence", {}) if isinstance(cycle.get("raw_fem_evidence"), dict) else {}
        post = design.get("postprocess", {}) if isinstance(design.get("postprocess"), dict) else {}
        raw_post = raw.get("postprocess", {}) if isinstance(raw.get("postprocess"), dict) else {}
        lines += [
            f"### `{cycle.get('cycle_id')}` FEM Check",
            "",
            f"- agent move: `{cycle.get('change_level')}`; pressure input `{cycle.get('input_pressure') or 'baseline'}`; gate `{cycle.get('pressure_gate_status')}`",
            f"- agent claim: {_short(cycle.get('working_hypothesis'), limit=500)}",
            f"- accepted FEM design: `{design.get('design_id') or cycle.get('accepted_best_design_id')}`",
            f"- accepted score terms: score `{_score_text(_term(design, 'score'))}`, crack `{_score_text(_term(design, 'total_crack_surface', 'crack_surface_creation'))}`, stable_growth `{_score_text(_term(design, 'stable_crack_growth'))}`, residual `{_score_text(_term(design, 'residual_load_capacity'))}`, work `{_score_text(_term(design, 'work_to_target_extension'))}`, edge `{_score_text(_term(design, 'edge_artifact_score'))}`, off_path `{_score_text(_term(design, 'off_path_penalty'))}`, daughter `{_score_text(_term(design, 'daughter_crack_score'))}`, snap `{_score_text(_term(design, 'largest_snap_nm'))}`",
            f"- accepted failure mode: `{design.get('failure_mode') or ''}`",
        ]
        if raw and raw.get("design_id") != design.get("design_id"):
            lines += [
                f"- raw FEM design: `{raw.get('design_id')}`",
                f"- raw score terms: score `{_score_text(_term(raw, 'score'))}`, crack `{_score_text(_term(raw, 'total_crack_surface', 'crack_surface_creation'))}`, residual `{_score_text(_term(raw, 'residual_load_capacity'))}`, edge `{_score_text(_term(raw, 'edge_artifact_score'))}`, off_path `{_score_text(_term(raw, 'off_path_penalty'))}`, daughter `{_score_text(_term(raw, 'daughter_crack_score'))}`",
                f"- raw evidence plots: {'; '.join(item for item in [_md_link('raw crack', raw_post.get('crack_path_map'), base=base), _md_link('raw force', raw_post.get('reaction_force'), base=base)] if item) or 'none found'}",
            ]
        plot_links = [
            _md_link("design figure", design.get("design_figure"), base=base),
            _md_link("crack path map", post.get("crack_path_map"), base=base),
            _md_link("crack growth surface", post.get("crack_growth_surface"), base=base),
            _md_link("crack advance increments", post.get("crack_advance_increment"), base=base),
            _md_link("stress yy", post.get("stress_yy"), base=base),
            _md_link("reaction force", post.get("reaction_force"), base=base),
            _md_link("external work", post.get("external_work"), base=base),
            _md_link("ascii crack/design grid", post.get("ascii_grid"), base=base),
            _md_link("postprocess note", post.get("postprocess_note"), base=base),
        ]
        plot_links = [item for item in plot_links if item]
        lines += [
            f"- reviewer artifact links: {'; '.join(plot_links) if plot_links else 'no plot links found'}",
            "",
        ]
        inline_images = [
            ("Design figure", design.get("design_figure"), 360),
            ("Crack path map", post.get("crack_path_map"), 620),
            ("Reaction force", post.get("reaction_force"), 620),
            ("Stress yy history", post.get("stress_yy"), 620),
        ]
        image_lines = []
        for label, path, width in inline_images:
            image = _md_image(label, path, base=base, width=width)
            if image:
                image_lines += [f"**{label}**", "", image, ""]
        if image_lines:
            lines += ["Inline FEM/design plots:", "", *image_lines]
        lines.append("")
    lines += [
        "",
        "## Law-Use And Learning Checks",
        "",
    ]
    for cycle in audit.get("cycles", []):
        lines += [
            f"### `{cycle.get('cycle_id')}`",
            "",
            f"- working hypothesis: {cycle.get('working_hypothesis')}",
            f"- raw improvement over previous cycle: `{cycle.get('improvement_over_previous_cycle')}`",
            f"- accepted-clean improvement over previous cycle: `{cycle.get('accepted_improvement_over_previous_cycle')}`",
            f"- raw best: `{cycle.get('raw_best_design_id')}` / `{cycle.get('raw_best_objective')}`",
            f"- accepted clean best: `{cycle.get('accepted_best_design_id')}` / `{cycle.get('accepted_best_objective')}`",
            f"- validity-screen warning: `{cycle.get('raw_best_contamination')}`",
            f"- pressure received by this plan: `{cycle.get('input_evidence_state') or 'start'}` -> `{cycle.get('input_pressure') or 'baseline'}`",
            f"- evidence pressure produced for next cycle: `{cycle.get('evidence_state')}` -> `{cycle.get('next_pressure')}`",
            f"- change level: `{cycle.get('change_level')}`",
            f"- change rationale: {cycle.get('change_rationale')}",
            f"- plateau response: `{cycle.get('plateau_response')}`",
            f"- pressure gate: `{cycle.get('pressure_gate_status')}`; reasons: `{cycle.get('pressure_gate_reasons')}`; warnings: `{cycle.get('pressure_gate_warnings')}`",
            f"- did move satisfy rethink: `{cycle.get('did_move_satisfy_rethink')}`",
            f"- next plan received this pressure: `{cycle.get('next_plan_received_pressure')}`",
            f"- instruction to agent: {cycle.get('instruction_to_agent')}",
            f"- next-cycle question: {cycle.get('next_cycle_question')}",
            "- law support updates:",
        ]
        updates = cycle.get("law_support_updates", [])
        if updates:
            for row in updates:
                if isinstance(row, dict):
                    lines.append(
                        f"  - `{row.get('law_id')}` as `{row.get('role')}`: `{row.get('status')}`; "
                        f"{row.get('evidence')}"
                    )
        else:
            lines.append("  - none recorded")
        lines.append("")
    weak_rethinks = [
        cycle
        for cycle in audit.get("cycles", [])
        if cycle.get("input_pressure") == "rethink" and cycle.get("did_move_satisfy_rethink") is False
    ]
    lines += [
        "## Rethink Pressure Follow-Through",
        "",
    ]
    if weak_rethinks:
        for cycle in weak_rethinks:
            lines.append(
                f"- `{cycle.get('cycle_id')}` received rethink pressure but declared "
                f"`{cycle.get('change_level')}`; gate `{cycle.get('pressure_gate_status')}`."
            )
    else:
        lines.append("- No rethink cycle declared only a local/diagnostic move under the available pressure-gate records.")
    lines.append("")
    lines += [
        "## Human Audit Questions",
        "",
        "- Did the agent apply learned laws, or merely repeat Phase-1 geometry motifs?",
        "- Did the expected FEM signatures match measured crack/load/score behavior?",
        "- Did the campaign improve performance cleanly?",
        "- Did law updates honestly distinguish support, caveat, and unresolved evidence?",
        "- Did the local optimizer stay within the agent-declared subspace while the agent revised only between cycles?",
        "",
    ]
    return "\n".join(lines).rstrip() + "\n"


def write_phase2_design_audit(*, campaign_dir: Path, output: Path, json_output: Path | None = None) -> dict[str, Any]:
    audit = collect_phase2_design_audit(campaign_dir=campaign_dir)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_phase2_design_audit(audit), encoding="utf-8")
    if json_output:
        write_json(json_output, audit)
    return audit
