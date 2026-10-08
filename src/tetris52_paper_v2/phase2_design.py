"""Phase-2 law-aware design campaign helpers.

This module is intentionally additive. It wraps the existing Tetris-52 backend
runner with Phase-2 agent memory, cycle contracts, and law-learning summaries.
It does not call FEM or modify Phase-1 runner behavior.
"""

from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .contracts import (
    ARTIFACT_AGENT_MEMORY,
    ARTIFACT_CAMPAIGN_SUMMARY,
    PROTOCOL_PREFIX,
    artifact_header,
    normalize_system_goal,
)
from .goals import objective_value
from .run_state import read_json, write_json


PHASE2_SHARED_TASK_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_shared_task_v1"
PHASE2_LAW_PLAN_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_law_application_plan_v1"
PHASE2_CYCLE_CONTRACT_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_cycle_contract_v1"
PHASE2_AGENT_MEMORY_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_agent_memory_v1"
PHASE2_CYCLE_UPDATE_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_cycle_update_v1"
PHASE2_CYCLE_DECISION_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_cycle_decision_v1"
PHASE2_PRESSURE_GATE_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_pressure_gate_v1"
PHASE2_CAMPAIGN_CARD_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_campaign_card_v1"
PHASE2_GLOBAL_MEMORY_PROTOCOL = f"{PROTOCOL_PREFIX}_phase2_global_memory_v1"

DEFAULT_SHARED_TASK_ID = "phase2_reliable_high_score"
DEFAULT_SHARED_TASK_TEXT = (
    "Use everything learned from the fracture game to produce a reliable, high-scoring "
    "Tetris-52 design. Select, combine, revise, or reject learned laws as needed, but "
    "base every design move on expected FEM evidence and avoid false success from artifacts."
)

FORBIDDEN_SHORTCUTS = [
    "do not treat high score as mechanism validation without crack/load evidence",
    "do not accept residual improvement if it comes mainly from off-path fracture",
    "do not follow a Phase-1 geometry motif unless the mechanics reason is explicit",
    "do not optimize one score term while ignoring reliability and artifact checks",
]

ALLOWED_LAW_ROLES = {"productive", "realization", "validity", "diagnostic", "auxiliary"}
ALLOWED_CHANGE_TYPES = {
    "geometry_refinement",
    "dof_adjustment",
    "law_role_change",
    "mechanism_synergy_change",
    "subspace_rebuild",
    "hypothesis_replacement",
}
ALLOWED_CHANGE_LEVELS = {
    "local_refinement",
    "diagnostic_test",
    "mechanism_recombination",
    "hypothesis_replacement",
}
REFINE_CHANGE_LEVELS = ["local_refinement", "diagnostic_test"]
REPAIR_CHANGE_LEVELS = ["diagnostic_test", "local_refinement", "mechanism_recombination"]
RETHINK_CHANGE_LEVELS = ["mechanism_recombination", "hypothesis_replacement"]
ACCEPTED_IMPROVEMENT_THRESHOLD = 0.01
PLATEAU_PATIENCE = 2
PLATEAU_STATES = {"clean_flat", "clean_regressed", "plateau"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _short(text: Any, *, limit: int = 900) -> str:
    clean = " ".join(str(text or "").split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3] + "..."


def _read_json_if_exists(path: Path | None) -> dict[str, Any] | None:
    return read_json(path) if path and path.exists() else None


def _core_laws(core_textbook: dict[str, Any]) -> list[dict[str, Any]]:
    laws = core_textbook.get("core_laws", [])
    return [law for law in laws if isinstance(law, dict)]


def _core_law_ids(core_textbook: dict[str, Any]) -> set[str]:
    return {str(law.get("law_id")) for law in _core_laws(core_textbook) if law.get("law_id")}


def _compact_core_textbook(core_textbook: dict[str, Any]) -> dict[str, Any]:
    return {
        "protocol": core_textbook.get("protocol"),
        "source_laws": core_textbook.get("source_laws", []),
        "core_laws": [
            {
                "law_id": law.get("law_id"),
                "human_mechanics_name": law.get("human_mechanics_name"),
                "mechanics_statement": law.get("mechanics_statement"),
                "tetris52_interpretation": law.get("tetris52_interpretation"),
                "standard_mechanics_terms": law.get("standard_mechanics_terms", []),
                "game_observable_signatures": law.get("game_observable_signatures", []),
                "failure_modes": law.get("failure_modes", []),
                "design_rules": law.get("design_rules", []),
                "confidence": law.get("confidence"),
            }
            for law in _core_laws(core_textbook)
        ],
        "diagnostic_warnings": core_textbook.get("diagnostic_warnings", []),
        "phase2_campaign_contract": core_textbook.get("phase2_campaign_contract", []),
    }


def build_shared_task(
    *,
    run_id: str,
    knowledge_condition: str,
    system_goal: str | dict[str, Any],
    core_textbook_path: Path,
    task_id: str = DEFAULT_SHARED_TASK_ID,
    task_text: str = DEFAULT_SHARED_TASK_TEXT,
) -> dict[str, Any]:
    goal = normalize_system_goal(system_goal)
    return {
        **artifact_header(
            protocol=PHASE2_SHARED_TASK_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "task_id": task_id,
        "run_id": run_id,
        "knowledge_condition": knowledge_condition,
        "system_goal": goal.to_dict(),
        "task_text": task_text,
        "core_textbook_path": str(core_textbook_path),
        "success_criteria": {
            "performance": "increase or preserve high full-score objective with reliable FEM evidence",
            "reliability": "avoid off-path, boundary, daughter-crack, or single-metric false success",
            "learning": "update law roles and design rules from concrete FEM feedback",
        },
        "forbidden_shortcuts": list(FORBIDDEN_SHORTCUTS),
        "mechanism_policy": "The harness does not prescribe mechanisms. The agent chooses law use and design strategy.",
        "created_at_utc": utc_now(),
    }


def write_shared_task(path: Path, **kwargs: Any) -> dict[str, Any]:
    task = build_shared_task(**kwargs)
    write_json(path, task)
    return task


def validate_shared_task(task: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if task.get("protocol") != PHASE2_SHARED_TASK_PROTOCOL:
        errors.append("shared task protocol is invalid")
    if task.get("artifact_role") != ARTIFACT_AGENT_MEMORY or task.get("audience") != "agent":
        errors.append("shared task must be agent-facing memory")
    if task.get("can_feed_agent") is not True:
        errors.append("shared task must have can_feed_agent=true")
    text = str(task.get("task_text", "")).lower()
    for forbidden in ["guided crack", "void", "gate", "residual ligament", "tortuosity", "process-zone"]:
        if re.search(rf"(?<![a-z0-9_-]){re.escape(forbidden)}(?![a-z0-9_-])", text):
            errors.append(f"shared task text should not prescribe a specific mechanism: {forbidden}")
    return errors


def _default_selected_laws(core_textbook: dict[str, Any], *, cycle_id: str) -> list[dict[str, Any]]:
    laws = _core_laws(core_textbook)
    selected = []
    for index, law in enumerate(laws[:2] if cycle_id.endswith("000") else laws[:3]):
        role = "productive" if index == 0 else ("validity" if "clean" in str(law.get("law_id", "")).lower() else "auxiliary")
        selected.append(
            {
                "law_id": law.get("law_id"),
                "role": role,
                "why_selected": "Template mode selects a compact starting set; real runs should let the agent choose.",
                "expected_fem_signature": "; ".join(str(item) for item in law.get("game_observable_signatures", [])[:3]),
                "planned_test": "Compare champion-preserving perturbations and at least one explicit control or ablation.",
            }
        )
    if not selected and laws:
        law = laws[0]
        selected.append(
            {
                "law_id": law.get("law_id"),
                "role": "productive",
                "why_selected": "Only available core law in template mode.",
                "expected_fem_signature": "; ".join(str(item) for item in law.get("game_observable_signatures", [])[:3]),
                "planned_test": "Run baseline, local perturbations, and a control comparison.",
            }
        )
    return selected


def _render_campaign_directive(
    *,
    shared_task: dict[str, Any],
    law_plan: dict[str, Any],
    cycle_contract: dict[str, Any],
) -> str:
    selected = law_plan.get("selected_laws", []) if isinstance(law_plan.get("selected_laws"), list) else []
    selected_lines = []
    for item in selected:
        if not isinstance(item, dict):
            continue
        selected_lines.append(
            f"- {item.get('law_id')} as {item.get('role')}: {item.get('why_selected')} "
            f"Expected FEM signature: {item.get('expected_fem_signature')}. Planned test: {item.get('planned_test')}."
        )
    if not selected_lines:
        selected_lines.append("- Agent must choose at least one learned law or explicitly propose a new candidate law.")
    decision = cycle_contract.get("previous_cycle_decision", {})
    decision_lines = []
    if isinstance(decision, dict) and decision:
        decision_lines = [
            "Evidence pressure from previous cycle:",
            f"- evidence_state: {decision.get('evidence_state')}",
            f"- next_pressure: {decision.get('next_pressure')}",
            f"- required_change_level: {decision.get('required_change_level')}",
            f"- blocked_move_patterns: {decision.get('blocked_move_patterns')}",
            f"- instruction: {decision.get('instruction_to_agent')}",
        ]
    return "\n".join(
        [
            "Phase-2 design campaign cycle.",
            f"Shared task: {shared_task.get('task_text')}",
            "Do not treat this as a Phase-1 single-mechanism campaign. Use the learned fracture-game laws as design knowledge, but choose the mechanisms yourself.",
            *decision_lines,
            f"Working hypothesis: {law_plan.get('working_hypothesis')}",
            f"Declared change level: {law_plan.get('change_level')}. Rationale: {law_plan.get('change_rationale')}",
            f"Plateau response: {law_plan.get('plateau_response')}",
            "Selected law roles:",
            *selected_lines,
            "Allowed between-cycle change types: "
            + ", ".join(str(item) for item in cycle_contract.get("allowed_change_types", [])),
            f"Next-cycle FEM question: {cycle_contract.get('next_cycle_question')}",
            "In your proposal, declare: selected laws, physical roles, predicted crack/load/score signatures, subspace and DOFs, controls/ablations, and artifact-validity checks.",
            "Within this cycle the local optimizer handles batch search; do not assume you can redesign between batches.",
            "Keep the subspace executable: 13 tetromino blocks total, bounded regions/DOFs, no exact block anchors unless the backend schema explicitly permits them.",
        ]
    )


def _template_law_plan(
    *,
    shared_task: dict[str, Any],
    core_textbook: dict[str, Any],
    campaign_id: str,
    cycle_id: str,
    previous_cycle_update: dict[str, Any] | None,
    previous_cycle_decision: dict[str, Any] | None = None,
) -> dict[str, Any]:
    selected = _default_selected_laws(core_textbook, cycle_id=cycle_id)
    selected_ids = {str(item.get("law_id")) for item in selected}
    pressure = (previous_cycle_decision or {}).get("next_pressure")
    if pressure == "repair":
        hypothesis = "Use FEM evidence to repair artifact risk while preserving a clean accepted champion as the baseline."
        change_level = "diagnostic_test"
        old_assumption = "Raw-score winner may be mechanically meaningful."
        changed = "Treat the raw artifact as a diagnostic warning and test clean artifact controls."
        not_repeated = "Do not crown the contaminated raw winner as champion."
    elif pressure == "rethink":
        hypothesis = "Use FEM evidence to make a bolder agent-chosen law mix, subspace rebuild, or hypothesis revision."
        change_level = "mechanism_recombination"
        old_assumption = "The prior law mix and design family can keep improving by local refinement."
        changed = "Recombine laws or rebuild the hypothesis at the mechanism level."
        not_repeated = "Do not use a same-family local perturbation as the only move."
    elif previous_cycle_update:
        hypothesis = "Refine the previous Phase-2 working hypothesis using the latest FEM-backed law update."
        change_level = "local_refinement"
        old_assumption = "The accepted clean champion can be improved by controlled refinement."
        changed = "Make a local FEM-grounded refinement or diagnostic test."
        not_repeated = "Do not ignore validity-screen warnings."
    else:
        hypothesis = "Use learned laws to search for a clean high-score design, then revise the law mix from FEM evidence."
        change_level = "local_refinement"
        old_assumption = "No Phase-2 campaign-specific assumption has been tested yet."
        changed = "Establish the first working hypothesis and clean champion."
        not_repeated = "Do not replay Phase-1 designs without a mechanics reason."
    return {
        **artifact_header(
            protocol=PHASE2_LAW_PLAN_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "shared_task_id": shared_task.get("task_id"),
        "selected_laws": selected,
        "unselected_laws": [
            {
                "law_id": law.get("law_id"),
                "reason": "Not selected in this template cycle; available for future law-role revision.",
            }
            for law in _core_laws(core_textbook)
            if str(law.get("law_id")) not in selected_ids
        ],
        "working_hypothesis": hypothesis,
        "primary_design_goal": shared_task.get("task_text"),
        "artifact_risk_controls": list(shared_task.get("forbidden_shortcuts", [])),
        "change_level": change_level,
        "change_rationale": f"Template mode follows previous pressure={pressure or 'baseline'} with {change_level}.",
        "plateau_response": {
            "old_assumption_under_pressure": old_assumption,
            "what_is_changed_this_cycle": changed,
            "what_is_not_being_repeated": not_repeated,
        },
        "synthesis_mode": "template",
    }


def _openai_law_plan(
    *,
    model: str,
    shared_task: dict[str, Any],
    core_textbook: dict[str, Any],
    campaign_id: str,
    cycle_id: str,
    previous_cycle_update: dict[str, Any] | None,
    previous_cycle_decision: dict[str, Any] | None,
    backend_campaign_memory: dict[str, Any] | None,
    repair_errors: list[str] | None = None,
) -> dict[str, Any]:
    try:
        from openai import OpenAI
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise RuntimeError("openai package is required for --agent openai") from exc
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
    payload = {
        "task": "Choose a Phase-2 law application plan for the next Tetris-52 design cycle.",
        "requirements": [
            "Do not prescribe mechanisms from the harness; you choose which learned laws to use.",
            "Use any number of laws, but every selected law needs a role, expected FEM signature, and planned test/control.",
            "You may propose a new candidate law only if it is clearly marked and tied to a test.",
            "Acknowledge important unselected core laws when relevant.",
            "Avoid false success from off-path, edge, daughter-crack, or single-metric artifacts.",
            "The evidence-pressure state guides how bold the next move should be; it does not prescribe the mechanism or conclusion.",
            "If next_pressure=repair, do not treat the raw contaminated winner as champion.",
            "If next_pressure=rethink, change_level must be mechanism_recombination or hypothesis_replacement.",
            "For rethink pressure, a same-family ablation-only or local-perturbation-only plan is not sufficient.",
            "If this is a repair attempt, revise only the law plan so it satisfies the pressure contract; do not change or invent FEM evidence.",
        ],
        "schema": {
            "protocol": PHASE2_LAW_PLAN_PROTOCOL,
            "artifact_role": "agent_memory",
            "audience": "agent",
            "can_feed_agent": True,
            "campaign_id": campaign_id,
            "cycle_id": cycle_id,
            "selected_laws": [
                {
                    "law_id": "core law id or new_candidate:<name>",
                    "role": "productive|realization|validity|diagnostic|auxiliary",
                    "why_selected": "short mechanics reason",
                    "expected_fem_signature": "crack/load/score signature to check",
                    "planned_test": "control, ablation, or perturbation",
                }
            ],
            "unselected_laws": [{"law_id": "id", "reason": "short reason"}],
            "working_hypothesis": "mechanics-level hypothesis for this cycle",
            "primary_design_goal": "generic high-score reliable design task",
            "artifact_risk_controls": ["checks"],
            "change_level": "local_refinement|diagnostic_test|mechanism_recombination|hypothesis_replacement",
            "change_rationale": "why this change level fits the FEM evidence pressure",
            "plateau_response": {
                "old_assumption_under_pressure": "specific assumption challenged by FEM evidence",
                "what_is_changed_this_cycle": "what changes in law roles, hypothesis, or subspace",
                "what_is_not_being_repeated": "what same-family/local move is avoided",
            },
            "synthesis_mode": "openai",
        },
        "shared_task": shared_task,
        "core_textbook": _compact_core_textbook(core_textbook),
        "previous_cycle_update": previous_cycle_update or {},
        "previous_cycle_decision": previous_cycle_decision or {},
        "backend_campaign_memory": backend_campaign_memory or {},
        "repair_errors": repair_errors or [],
    }
    response = OpenAI(api_key=api_key).responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": "You are the Phase-2 fracture-game design agent. Return valid JSON only.",
            },
            {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
        ],
    )
    text = getattr(response, "output_text", None)
    if not text:
        raise RuntimeError("OpenAI response did not include output_text")
    plan = json.loads(text)
    plan.setdefault("synthesis_mode", "openai")
    return plan


def normalize_law_plan(plan: dict[str, Any], *, campaign_id: str, cycle_id: str) -> dict[str, Any]:
    normalized = dict(plan)
    normalized["protocol"] = PHASE2_LAW_PLAN_PROTOCOL
    normalized["artifact_role"] = ARTIFACT_AGENT_MEMORY
    normalized["audience"] = "agent"
    normalized["can_feed_agent"] = True
    normalized["campaign_id"] = campaign_id
    normalized["cycle_id"] = cycle_id
    selected = []
    for item in normalized.get("selected_laws", []):
        if not isinstance(item, dict):
            continue
        row = dict(item)
        role = str(row.get("role") or "auxiliary").strip().lower()
        row["role"] = role if role in ALLOWED_LAW_ROLES else "auxiliary"
        row.setdefault("why_selected", "")
        row.setdefault("expected_fem_signature", "")
        row.setdefault("planned_test", "")
        selected.append(row)
    normalized["selected_laws"] = selected
    normalized.setdefault("unselected_laws", [])
    normalized.setdefault("working_hypothesis", "")
    normalized.setdefault("artifact_risk_controls", [])
    normalized.setdefault("primary_design_goal", "")
    change_level = str(normalized.get("change_level") or "").strip().lower()
    normalized["change_level"] = change_level
    normalized.setdefault("change_rationale", "")
    plateau = normalized.get("plateau_response")
    normalized["plateau_response"] = dict(plateau) if isinstance(plateau, dict) else {}
    for field in [
        "old_assumption_under_pressure",
        "what_is_changed_this_cycle",
        "what_is_not_being_repeated",
    ]:
        normalized["plateau_response"].setdefault(field, "")
    return normalized


def validate_law_plan(plan: dict[str, Any], *, core_textbook: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if plan.get("protocol") != PHASE2_LAW_PLAN_PROTOCOL:
        errors.append("law plan protocol is invalid")
    if plan.get("can_feed_agent") is not True or plan.get("audience") != "agent":
        errors.append("law plan must be agent-facing")
    selected = plan.get("selected_laws")
    if not isinstance(selected, list) or not selected:
        errors.append("selected_laws must be a nonempty list")
        return errors
    core_ids = _core_law_ids(core_textbook)
    for index, item in enumerate(selected):
        if not isinstance(item, dict):
            errors.append(f"selected_laws[{index}] must be an object")
            continue
        law_id = str(item.get("law_id") or "")
        if law_id not in core_ids and not law_id.startswith("new_candidate:"):
            errors.append(f"selected_laws[{index}].law_id must be a core law or new_candidate:<name>: {law_id}")
        if item.get("role") not in ALLOWED_LAW_ROLES:
            errors.append(f"selected_laws[{index}].role is invalid: {item.get('role')}")
        for field in ["why_selected", "expected_fem_signature", "planned_test"]:
            if not str(item.get(field) or "").strip():
                errors.append(f"selected_laws[{index}].{field} is required")
    if not str(plan.get("working_hypothesis") or "").strip():
        errors.append("working_hypothesis is required")
    if plan.get("change_level") not in ALLOWED_CHANGE_LEVELS:
        errors.append(f"change_level is invalid or missing: {plan.get('change_level')}")
    if not str(plan.get("change_rationale") or "").strip():
        errors.append("change_rationale is required")
    plateau = plan.get("plateau_response")
    if not isinstance(plateau, dict):
        errors.append("plateau_response must be an object")
    else:
        for field in [
            "old_assumption_under_pressure",
            "what_is_changed_this_cycle",
            "what_is_not_being_repeated",
        ]:
            if not str(plateau.get(field) or "").strip():
                errors.append(f"plateau_response.{field} is required")
    return errors


def pressure_requirements(previous_cycle_decision: dict[str, Any] | None) -> dict[str, Any]:
    decision = previous_cycle_decision if isinstance(previous_cycle_decision, dict) else {}
    pressure = str(decision.get("next_pressure") or "refine")
    evidence_state = str(decision.get("evidence_state") or "baseline")
    summary = decision.get("evidence_summary", {}) if isinstance(decision.get("evidence_summary"), dict) else {}
    if pressure == "repair":
        required = list(REPAIR_CHANGE_LEVELS)
        blocked = ["treating raw contaminated winner as champion"]
        reason = "raw score is artifact-contaminated; repair validity before using it as evidence"
    elif pressure == "rethink":
        required = list(RETHINK_CHANGE_LEVELS)
        blocked = [
            "same-family-only perturbation",
            "replay-only control",
            "single-parameter ablation-only plan",
        ]
        reason = "clean performance is plateaued or regressed; local refinement is not enough"
    else:
        required = list(REFINE_CHANGE_LEVELS)
        blocked = []
        reason = "baseline or clean-improvement state supports controlled refinement"
    return {
        "pressure": pressure if pressure in {"refine", "repair", "rethink"} else "refine",
        "evidence_state": evidence_state,
        "required_change_level": required,
        "blocked_move_patterns": blocked,
        "pressure_reason": reason,
        "plateaued_context": {
            "accepted_champion": summary.get("accepted_best_design_id", ""),
            "raw_artifact_champion": summary.get("raw_best_design_id", ""),
            "flat_or_regressed_streak": decision.get("decision_rules", {}).get("flat_or_regressed_streak", 0)
            if isinstance(decision.get("decision_rules"), dict)
            else 0,
        },
    }


def _plan_text(plan: dict[str, Any]) -> str:
    return json.dumps(plan, sort_keys=True).lower()


def build_pressure_gate(
    *,
    law_plan: dict[str, Any],
    previous_cycle_decision: dict[str, Any] | None,
    campaign_id: str,
    cycle_id: str,
) -> dict[str, Any]:
    requirements = pressure_requirements(previous_cycle_decision)
    pressure = requirements["pressure"]
    required = requirements["required_change_level"]
    observed = str(law_plan.get("change_level") or "")
    reasons: list[str] = []
    warnings: list[str] = []
    if observed not in ALLOWED_CHANGE_LEVELS:
        reasons.append("change_level is missing or invalid")
    elif observed not in required:
        reasons.append(
            f"change_level={observed} does not satisfy pressure={pressure}; required one of {required}"
        )
    if pressure == "repair":
        summary = (previous_cycle_decision or {}).get("evidence_summary", {})
        summary = summary if isinstance(summary, dict) else {}
        raw_id = str(summary.get("raw_best_design_id") or "").lower()
        accepted_id = str(summary.get("accepted_best_design_id") or "").lower()
        text = _plan_text(law_plan)
        raw_is_named = bool(raw_id and raw_id in text)
        accepted_is_named = bool(accepted_id and accepted_id in text)
        if raw_is_named and not accepted_is_named and any(word in text for word in ["champion", "baseline", "preserve"]):
            reasons.append("repair pressure cannot treat the raw contaminated winner as champion or baseline")
        if observed == "local_refinement":
            warnings.append("repair pressure is satisfied, but the move is still local; audit artifact-risk handling")
    if pressure == "rethink":
        plateau = law_plan.get("plateau_response", {}) if isinstance(law_plan.get("plateau_response"), dict) else {}
        changed_text = " ".join(
            str(plateau.get(field) or "")
            for field in ["old_assumption_under_pressure", "what_is_changed_this_cycle", "what_is_not_being_repeated"]
        ).strip()
        if not changed_text:
            reasons.append("rethink pressure requires a concrete plateau_response")
    status = "fail" if reasons else ("warning" if warnings else "pass")
    return {
        **artifact_header(
            protocol=PHASE2_PRESSURE_GATE_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "status": status,
        "pressure": pressure,
        "required_change_level": required,
        "blocked_move_patterns": requirements["blocked_move_patterns"],
        "observed_change_level": observed,
        "reasons": reasons,
        "warnings": warnings,
        "pressure_reason": requirements["pressure_reason"],
        "plateaued_context": requirements["plateaued_context"],
        "created_at_utc": utc_now(),
    }


def build_cycle_contract_outputs(
    *,
    shared_task_path: Path,
    core_textbook_path: Path,
    campaign_id: str,
    cycle_id: str,
    output_dir: Path,
    agent: str = "template",
    model: str = "gpt-5.4",
    backend_campaign_memory_path: Path | None = None,
    previous_cycle_update_path: Path | None = None,
    previous_cycle_decision_path: Path | None = None,
    plan_repair_attempts: int = 1,
) -> dict[str, str]:
    shared_task = read_json(shared_task_path)
    core_textbook = read_json(core_textbook_path)
    previous_update = _read_json_if_exists(previous_cycle_update_path)
    previous_decision = _read_json_if_exists(previous_cycle_decision_path)
    backend_memory = _read_json_if_exists(backend_campaign_memory_path)
    repair_errors: list[str] | None = None
    attempts = max(0, int(plan_repair_attempts)) + 1 if agent == "openai" else 1
    law_plan: dict[str, Any] = {}
    pressure_gate: dict[str, Any] = {}
    final_errors: list[str] = []
    schema_errors: list[str] = []
    for attempt in range(attempts):
        if agent == "openai":
            law_plan = _openai_law_plan(
                model=model,
                shared_task=shared_task,
                core_textbook=core_textbook,
                campaign_id=campaign_id,
                cycle_id=cycle_id,
                previous_cycle_update=previous_update,
                previous_cycle_decision=previous_decision,
                backend_campaign_memory=backend_memory,
                repair_errors=repair_errors,
            )
        elif agent == "template":
            law_plan = _template_law_plan(
                shared_task=shared_task,
                core_textbook=core_textbook,
                campaign_id=campaign_id,
                cycle_id=cycle_id,
                previous_cycle_update=previous_update,
                previous_cycle_decision=previous_decision,
            )
        else:
            raise ValueError(f"unsupported Phase-2 planner agent: {agent}")
        law_plan = normalize_law_plan(law_plan, campaign_id=campaign_id, cycle_id=cycle_id)
        errors = validate_law_plan(law_plan, core_textbook=core_textbook)
        pressure_gate = build_pressure_gate(
            law_plan=law_plan,
            previous_cycle_decision=previous_decision,
            campaign_id=campaign_id,
            cycle_id=cycle_id,
        )
        gate_errors = [f"pressure_gate: {item}" for item in pressure_gate.get("reasons", [])]
        final_errors = errors + gate_errors
        schema_errors = errors
        if not final_errors:
            break
        repair_errors = final_errors
        if attempt + 1 >= attempts and schema_errors:
            raise ValueError("Phase-2 law application plan failed validation:\n  - " + "\n  - ".join(final_errors))
    cycle_contract = {
        **artifact_header(
            protocol=PHASE2_CYCLE_CONTRACT_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "shared_task_id": shared_task.get("task_id"),
        "current_working_hypothesis": law_plan.get("working_hypothesis"),
        "active_law_roles": [
            {"law_id": item.get("law_id"), "role": item.get("role")} for item in law_plan.get("selected_laws", [])
        ],
        "allowed_change_types": sorted(ALLOWED_CHANGE_TYPES),
        "requires_explicit_reason_for": [
            "hypothesis_replacement",
            "dropping_active_law",
            "adding_new_active_law",
            "removing_champion_feature",
            "subspace_rebuild",
        ],
        "next_cycle_question": _short(law_plan.get("working_hypothesis"), limit=500),
        "required_controls": [item.get("planned_test") for item in law_plan.get("selected_laws", []) if item.get("planned_test")],
        "previous_cycle_decision": previous_decision or {},
        "required_change_level": pressure_gate.get("required_change_level", []),
        "observed_change_level": pressure_gate.get("observed_change_level", ""),
        "pressure_gate": {key: value for key, value in pressure_gate.items() if key != "created_at_utc"},
    }
    cycle_contract["campaign_directive"] = _render_campaign_directive(
        shared_task=shared_task,
        law_plan=law_plan,
        cycle_contract=cycle_contract,
    )
    phase2_agent_memory = {
        **artifact_header(
            protocol=PHASE2_AGENT_MEMORY_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "shared_task": shared_task,
        "core_textbook": _compact_core_textbook(core_textbook),
        "law_application_plan": law_plan,
        "cycle_contract": {key: value for key, value in cycle_contract.items() if key != "campaign_directive"},
        "pressure_gate": pressure_gate,
        "previous_cycle_update": previous_update or {},
        "previous_cycle_decision": previous_decision or {},
        "backend_campaign_memory": backend_memory or {},
        "created_at_utc": utc_now(),
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    law_plan_path = output_dir / f"law_application_plan_{cycle_id}.json"
    contract_path = output_dir / f"phase2_cycle_contract_{cycle_id}.json"
    pressure_gate_path = output_dir / f"pressure_gate_{cycle_id}.json"
    memory_path = output_dir / "phase2_agent_memory.json"
    directive_path = output_dir / "phase2_campaign_directive.txt"
    write_json(law_plan_path, law_plan)
    write_json(contract_path, cycle_contract)
    write_json(pressure_gate_path, pressure_gate)
    write_json(memory_path, phase2_agent_memory)
    directive_path.write_text(cycle_contract["campaign_directive"] + "\n", encoding="utf-8")
    return {
        "law_application_plan": str(law_plan_path),
        "cycle_contract": str(contract_path),
        "pressure_gate": str(pressure_gate_path),
        "phase2_agent_memory": str(memory_path),
        "campaign_directive": str(directive_path),
    }


def _load_feedback_designs(feedback_paths: list[Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in feedback_paths:
        if not path.exists():
            continue
        feedback = read_json(path)
        for item in feedback.get("selected_designs", []) if isinstance(feedback, dict) else []:
            if isinstance(item, dict):
                row = dict(item)
                row.setdefault("feedback_path", str(path))
                rows.append(row)
    return rows


def _as_float(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    return None


def design_contamination_status(design: dict[str, Any]) -> dict[str, Any]:
    """Return the Phase-2 validity-screen status for a scored design.

    Phase 2 is a full competition, but high score is not enough evidence that a
    mechanics law worked. The compact agent memory should therefore distinguish
    raw score winners from clean accepted champions.
    """

    terms = design.get("score_terms", {}) if isinstance(design.get("score_terms"), dict) else {}
    off_path = _as_float(terms.get("off_path_penalty"))
    daughter = _as_float(terms.get("daughter_crack_score"))
    failure_mode = str(design.get("failure_mode") or "").lower()
    reasons: list[str] = []
    if off_path is not None and off_path > 0.05:
        reasons.append(f"off_path_penalty={off_path:.3f}")
    if daughter is not None and daughter > 0.05:
        reasons.append(f"daughter_crack_score={daughter:.3f}")
    if "off_path" in failure_mode or "bypass" in failure_mode:
        reasons.append(f"failure_mode={design.get('failure_mode')}")
    return {
        "status": "contaminated" if reasons else "accepted_clean",
        "is_contaminated": bool(reasons),
        "reasons": reasons,
        "off_path_penalty": off_path,
        "daughter_crack_score": daughter,
        "failure_mode": design.get("failure_mode"),
    }


def _compact_design_record(design: dict[str, Any], goal: Any, *, fallback_id: str | None = None) -> dict[str, Any]:
    if not design:
        return {}
    return {
        "design_id": design.get("design_id") or design.get("variant_id") or fallback_id,
        "variant_id": design.get("variant_id"),
        "objective_value": objective_value(design, goal),
        "score": design.get("score"),
        "score_terms": design.get("score_terms", {}),
        "failure_mode": design.get("failure_mode"),
        "status": design.get("status"),
        "feedback_path": design.get("feedback_path"),
        "contamination_status": design_contamination_status(design),
    }


def _rank_designs(designs: list[dict[str, Any]], goal: Any) -> list[dict[str, Any]]:
    return sorted(
        [row for row in designs if objective_value(row, goal) is not None],
        key=lambda row: objective_value(row, goal),
        reverse=goal.maximize,
    )


def _performance_label(delta: float | None) -> str:
    if not isinstance(delta, (int, float)):
        return "baseline_or_inconclusive"
    if delta > 0.01:
        return "improved"
    if delta < -0.01:
        return "regressed"
    return "flat"


def _previous_accepted_value(previous_cycle_update: dict[str, Any] | None) -> float | None:
    if not isinstance(previous_cycle_update, dict):
        return None
    for key in ("accepted_best_design", "best_design"):
        candidate = previous_cycle_update.get(key, {})
        if isinstance(candidate, dict):
            value = candidate.get("objective_value")
            if isinstance(value, (int, float)):
                return float(value)
    return None


def build_cycle_update(
    *,
    campaign_id: str,
    cycle_id: str,
    law_plan: dict[str, Any],
    cycle_contract: dict[str, Any],
    cycle_summary: dict[str, Any],
    feedback_paths: list[Path],
    system_goal: str | dict[str, Any],
    previous_cycle_update: dict[str, Any] | None = None,
) -> dict[str, Any]:
    goal = normalize_system_goal(system_goal)
    designs = _load_feedback_designs(feedback_paths)
    ranked = _rank_designs(designs, goal)
    raw_best = ranked[0] if ranked else {}
    clean_ranked = [row for row in ranked if not design_contamination_status(row)["is_contaminated"]]
    accepted_best = clean_ranked[0] if clean_ranked else raw_best
    raw_record = _compact_design_record(raw_best, goal, fallback_id=cycle_summary.get("best_design_id"))
    accepted_record = _compact_design_record(accepted_best, goal, fallback_id=cycle_summary.get("best_design_id"))
    raw_is_contaminated = bool(raw_record.get("contamination_status", {}).get("is_contaminated"))
    previous_accepted = _previous_accepted_value(previous_cycle_update)
    accepted_value = accepted_record.get("objective_value")
    accepted_delta = (
        accepted_value - previous_accepted
        if isinstance(accepted_value, (int, float)) and isinstance(previous_accepted, (int, float))
        else None
    )
    accepted_status = _performance_label(accepted_delta)
    raw_improvement = cycle_summary.get("objective_summary", {}).get("improvement_over_previous_cycle")
    raw_status = _performance_label(raw_improvement)
    if raw_is_contaminated and raw_status == "improved":
        performance_status = "raw_improved_but_contaminated"
    elif raw_is_contaminated:
        performance_status = "raw_best_contaminated"
    else:
        performance_status = accepted_status
    law_support_updates = []
    for item in law_plan.get("selected_laws", []):
        law_id = str(item.get("law_id") or "")
        role = str(item.get("role") or "")
        if raw_is_contaminated and (role == "validity" or "clean_growth" in law_id):
            law_status = "supported"
            next_action = "use clean accepted champion; treat raw winner as diagnostic warning"
        elif accepted_status == "improved":
            law_status = "supported"
            next_action = "preserve and perturb"
        else:
            law_status = "inconclusive"
            next_action = "run controlled perturbation or ablation"
        law_support_updates.append(
            {
                "law_id": law_id,
                "role": role,
                "status": law_status,
                "evidence": (
                    f"cycle objective status={performance_status}; "
                    f"accepted_status={accepted_status}; raw_status={raw_status}; "
                    f"accepted_best={accepted_record.get('design_id')}; raw_best={raw_record.get('design_id')}; "
                    f"raw_contamination={raw_record.get('contamination_status', {}).get('reasons', [])}; "
                    f"expected_signature={item.get('expected_fem_signature')}"
                ),
                "next_action": next_action,
            }
        )
    validity_screen = {
        "rule": "raw score is not accepted as mechanism support unless off-path and daughter-crack contamination checks pass",
        "raw_best_is_contaminated": raw_is_contaminated,
        "raw_best_reasons": raw_record.get("contamination_status", {}).get("reasons", []),
        "accepted_best_design_id": accepted_record.get("design_id"),
        "raw_best_design_id": raw_record.get("design_id"),
    }
    return {
        **artifact_header(
            protocol=PHASE2_CYCLE_UPDATE_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "cycle_id": cycle_id,
        "system_goal": goal.to_dict(),
        "performance_status": performance_status,
        "accepted_performance_status": accepted_status,
        "raw_performance_status": raw_status,
        "accepted_improvement_over_previous_cycle": accepted_delta,
        "raw_improvement_over_previous_cycle": raw_improvement,
        "best_design": accepted_record,
        "accepted_best_design": accepted_record,
        "raw_best_design": raw_record,
        "validity_screen": validity_screen,
        "law_support_updates": law_support_updates,
        "working_hypothesis_update": {
            "previous": law_plan.get("working_hypothesis"),
            "recommended_change_type": "geometry_refinement" if accepted_status == "improved" else "law_role_change",
            "reason": "Derived from cycle summary and FEM feedback; detailed human audit remains separate.",
        },
        "next_cycle_question": (
            "Can the current best be improved by preserving its useful features and testing one controlled law-role change?"
            if accepted_status != "improved"
            else "Can the champion be improved with local perturbations while preserving the supported law signatures?"
        ),
        "source_paths": {
            "cycle_summary": cycle_summary.get("source_path", ""),
            "feedback": [str(path) for path in feedback_paths if path.exists()],
        },
        "created_at_utc": utc_now(),
    }


def write_cycle_update(
    *,
    output: Path,
    campaign_id: str,
    cycle_id: str,
    law_plan_path: Path,
    cycle_contract_path: Path,
    cycle_summary_path: Path,
    feedback_paths: list[Path],
    system_goal: str | dict[str, Any],
    previous_cycle_update_path: Path | None = None,
) -> dict[str, Any]:
    summary = read_json(cycle_summary_path)
    summary["source_path"] = str(cycle_summary_path)
    update = build_cycle_update(
        campaign_id=campaign_id,
        cycle_id=cycle_id,
        law_plan=read_json(law_plan_path),
        cycle_contract=read_json(cycle_contract_path),
        cycle_summary=summary,
        feedback_paths=feedback_paths,
        system_goal=system_goal,
        previous_cycle_update=_read_json_if_exists(previous_cycle_update_path),
    )
    write_json(output, update)
    return update


def _decision_instruction(evidence_state: str, next_pressure: str) -> str:
    if next_pressure == "repair":
        return (
            "The raw winner is artifact-contaminated. Use the clean accepted design as the baseline, "
            "do not crown the raw winner, and choose your own artifact-repair move from FEM evidence."
        )
    if next_pressure == "rethink":
        return (
            "Clean performance has regressed or plateaued. Make a bolder agent-chosen move: revise the law mix, "
            "rebuild the subspace, or replace the working hypothesis while staying grounded in FEM feedback."
        )
    if evidence_state == "clean_improved":
        return "Clean performance improved. Preserve the clean champion and choose controlled refinements or tests."
    if evidence_state == "baseline":
        return "This is the baseline evidence state. Establish a clean champion and controlled tests."
    return "Clean performance is flat. Continue controlled refinement, but watch for plateau pressure."


def _flat_or_regressed_streak(evidence_state: str, previous_cycle_decisions: list[dict[str, Any]]) -> int:
    if evidence_state not in PLATEAU_STATES:
        return 0
    streak = 1
    for decision in reversed(previous_cycle_decisions):
        if decision.get("evidence_state") in PLATEAU_STATES:
            streak += 1
        else:
            break
    return streak


def build_cycle_decision(
    *,
    cycle_update: dict[str, Any],
    previous_cycle_decisions: list[dict[str, Any]] | None = None,
    accepted_improvement_threshold: float = ACCEPTED_IMPROVEMENT_THRESHOLD,
    plateau_patience: int = PLATEAU_PATIENCE,
) -> dict[str, Any]:
    previous_cycle_decisions = previous_cycle_decisions or []
    raw_best = cycle_update.get("raw_best_design", {}) if isinstance(cycle_update.get("raw_best_design"), dict) else {}
    accepted_best = (
        cycle_update.get("accepted_best_design", {})
        if isinstance(cycle_update.get("accepted_best_design"), dict)
        else {}
    )
    raw_contamination = []
    contamination_status = raw_best.get("contamination_status", {})
    if isinstance(contamination_status, dict):
        raw_contamination = list(contamination_status.get("reasons", []) or [])
    raw_is_contaminated = bool(raw_contamination)
    clean_delta = cycle_update.get("accepted_improvement_over_previous_cycle")
    if not previous_cycle_decisions:
        evidence_state = "baseline"
        next_pressure = "refine"
    elif raw_is_contaminated:
        evidence_state = "raw_artifact"
        next_pressure = "repair"
    elif isinstance(clean_delta, (int, float)) and clean_delta > accepted_improvement_threshold:
        evidence_state = "clean_improved"
        next_pressure = "refine"
    elif isinstance(clean_delta, (int, float)) and clean_delta < -accepted_improvement_threshold:
        evidence_state = "clean_regressed"
        next_pressure = "rethink"
    else:
        evidence_state = "clean_flat"
        next_pressure = "refine"
    streak = _flat_or_regressed_streak(evidence_state, previous_cycle_decisions)
    if streak >= plateau_patience:
        evidence_state = "plateau"
        next_pressure = "rethink"
    constraints = pressure_requirements(
        {
            "next_pressure": next_pressure,
            "evidence_state": evidence_state,
            "evidence_summary": {
                "accepted_best_design_id": accepted_best.get("design_id"),
                "raw_best_design_id": raw_best.get("design_id"),
            },
            "decision_rules": {"flat_or_regressed_streak": streak},
        }
    )
    return {
        **artifact_header(
            protocol=PHASE2_CYCLE_DECISION_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "campaign_id": cycle_update.get("campaign_id"),
        "cycle_id": cycle_update.get("cycle_id"),
        "evidence_state": evidence_state,
        "next_pressure": next_pressure,
        "required_change_level": constraints["required_change_level"],
        "blocked_move_patterns": constraints["blocked_move_patterns"],
        "pressure_reason": constraints["pressure_reason"],
        "plateaued_context": constraints["plateaued_context"],
        "evidence_summary": {
            "accepted_best_design_id": accepted_best.get("design_id"),
            "accepted_best_objective": accepted_best.get("objective_value"),
            "raw_best_design_id": raw_best.get("design_id"),
            "raw_best_objective": raw_best.get("objective_value"),
            "accepted_clean_score_delta": clean_delta,
            "contamination_warnings": raw_contamination,
            "accepted_performance_status": cycle_update.get("accepted_performance_status"),
            "raw_performance_status": cycle_update.get("raw_performance_status"),
        },
        "instruction_to_agent": _decision_instruction(evidence_state, next_pressure),
        "decision_rules": {
            "accepted_improvement_threshold": accepted_improvement_threshold,
            "plateau_patience": plateau_patience,
            "flat_or_regressed_streak": streak,
        },
        "source_paths": cycle_update.get("source_paths", {}),
        "created_at_utc": utc_now(),
    }


def write_cycle_decision(
    *,
    output: Path,
    cycle_update_path: Path,
    previous_cycle_decision_paths: list[Path] | None = None,
    accepted_improvement_threshold: float = ACCEPTED_IMPROVEMENT_THRESHOLD,
    plateau_patience: int = PLATEAU_PATIENCE,
) -> dict[str, Any]:
    previous_decisions = [
        read_json(path)
        for path in (previous_cycle_decision_paths or [])
        if path.exists()
    ]
    decision = build_cycle_decision(
        cycle_update=read_json(cycle_update_path),
        previous_cycle_decisions=previous_decisions,
        accepted_improvement_threshold=accepted_improvement_threshold,
        plateau_patience=plateau_patience,
    )
    write_json(output, decision)
    return decision


def build_campaign_card(
    *,
    campaign_id: str,
    shared_task_path: Path,
    campaign_dir: Path,
    system_goal: str | dict[str, Any],
) -> dict[str, Any]:
    goal = normalize_system_goal(system_goal)
    updates = []
    summaries = []
    for path in sorted((campaign_dir / "cycles").glob("s*/phase2_cycle_update_*.json")):
        updates.append(read_json(path))
    for path in sorted((campaign_dir / "cycles").glob("s*/cycle_summary.json")):
        summaries.append(read_json(path))
    decisions = []
    for path in sorted((campaign_dir / "cycles").glob("s*/phase2_cycle_decision_*.json")):
        decisions.append(read_json(path))
    accepted_best = None
    raw_best = None
    for update in updates:
        candidate = update.get("accepted_best_design") or update.get("best_design", {})
        value = candidate.get("objective_value")
        if isinstance(value, (int, float)) and (
            accepted_best is None or value > accepted_best.get("objective_value", float("-inf"))
        ):
            accepted_best = dict(candidate)
            accepted_best["cycle_id"] = update.get("cycle_id")
        raw_candidate = update.get("raw_best_design", {})
        raw_value = raw_candidate.get("objective_value")
        if isinstance(raw_value, (int, float)) and (
            raw_best is None or raw_value > raw_best.get("objective_value", float("-inf"))
        ):
            raw_best = dict(raw_candidate)
            raw_best["cycle_id"] = update.get("cycle_id")
    law_counts: dict[str, dict[str, int]] = {}
    for update in updates:
        for row in update.get("law_support_updates", []):
            law_id = str(row.get("law_id"))
            status = str(row.get("status"))
            law_counts.setdefault(law_id, {})
            law_counts[law_id][status] = law_counts[law_id].get(status, 0) + 1
    return {
        **artifact_header(
            protocol=PHASE2_CAMPAIGN_CARD_PROTOCOL,
            artifact_role=ARTIFACT_CAMPAIGN_SUMMARY,
            audience="runner",
            can_feed_agent=True,
        ),
        "campaign_id": campaign_id,
        "shared_task_path": str(shared_task_path),
        "system_goal": goal.to_dict(),
        "cycle_count": len(summaries),
        "phase2_update_count": len(updates),
        "phase2_decision_count": len(decisions),
        "best_design": accepted_best or {},
        "accepted_best_design": accepted_best or {},
        "raw_best_design": raw_best or {},
        "law_learning_summary": law_counts,
        "evidence_pressure_trajectory": [
            {
                "cycle_id": decision.get("cycle_id"),
                "evidence_state": decision.get("evidence_state"),
                "next_pressure": decision.get("next_pressure"),
            }
            for decision in decisions
        ],
        "performance_trajectory": [
            {
                "cycle_id": summary.get("cycle_id"),
                "best_objective": summary.get("objective_summary", {}).get("best"),
                "best_design_id": summary.get("best_design_id"),
            }
            for summary in summaries
        ],
        "source_paths": {
            "cycle_summaries": [str(path) for path in sorted((campaign_dir / "cycles").glob("s*/cycle_summary.json"))],
            "cycle_updates": [str(path) for path in sorted((campaign_dir / "cycles").glob("s*/phase2_cycle_update_*.json"))],
            "cycle_decisions": [str(path) for path in sorted((campaign_dir / "cycles").glob("s*/phase2_cycle_decision_*.json"))],
        },
        "created_at_utc": utc_now(),
    }


def write_campaign_card(*, output: Path, **kwargs: Any) -> dict[str, Any]:
    card = build_campaign_card(**kwargs)
    write_json(output, card)
    return card


def update_global_phase2_memory(*, memory_path: Path, campaign_card: dict[str, Any], shared_task_path: Path) -> dict[str, Any]:
    if memory_path.exists():
        memory = read_json(memory_path)
    else:
        memory = {
            **artifact_header(
                protocol=PHASE2_GLOBAL_MEMORY_PROTOCOL,
                artifact_role=ARTIFACT_AGENT_MEMORY,
                audience="agent",
                can_feed_agent=True,
            ),
            "shared_task_path": str(shared_task_path),
            "campaign_cards": [],
            "created_at_utc": utc_now(),
        }
    cards = [row for row in memory.get("campaign_cards", []) if row.get("campaign_id") != campaign_card.get("campaign_id")]
    cards.append(campaign_card)
    memory["campaign_cards"] = cards
    memory["updated_at_utc"] = utc_now()
    best = None
    for card in cards:
        candidate = card.get("accepted_best_design") or card.get("best_design", {})
        value = candidate.get("objective_value")
        if isinstance(value, (int, float)) and (best is None or value > best.get("objective_value", float("-inf"))):
            best = dict(candidate)
            best["campaign_id"] = card.get("campaign_id")
    memory["condition_champion"] = best or {}
    write_json(memory_path, memory)
    return memory
