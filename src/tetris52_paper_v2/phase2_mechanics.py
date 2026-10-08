"""Phase-2 mechanics-understanding synthesis for Tetris-52 paper v2."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .contracts import ARTIFACT_AGENT_MEMORY, ARTIFACT_HUMAN_AUDIT, artifact_header, normalize_system_goal
from .run_state import read_json, write_json


MECHANISM_UNDERSTANDING_PROTOCOL = "tetris52_phase2_mechanism_understanding_v1"
MECHANICS_LAWS_PROTOCOL = "tetris52_phase2_mechanics_laws_v1"
CORE_MECHANICS_TEXTBOOK_PROTOCOL = "tetris52_phase2_core_mechanics_textbook_v1"
MASTER_STATE_PROTOCOL = "tetris52_phase2_master_state_v1"
AUDIT_PROTOCOL = "tetris52_phase2_mechanics_understanding_audit_v1"
LAWS_AUDIT_PROTOCOL = "tetris52_phase2_mechanics_laws_audit_v1"
CORE_TEXTBOOK_AUDIT_PROTOCOL = "tetris52_phase2_core_mechanics_textbook_audit_v1"

ALLOWED_MECHANISM_STATUSES = {
    "candidate",
    "partially_supported",
    "supported",
    "contradicted",
    "artifact_contaminated",
}
ALLOWED_CONFIDENCE = {"low", "partial", "moderate", "high"}

STATUS_ALIASES = {
    "unsupported": "contradicted",
    "not_supported": "contradicted",
    "inconclusive": "candidate",
    "unclear": "candidate",
    "artifact": "artifact_contaminated",
    "artifact_contaminated_but_high_value": "artifact_contaminated",
    "off_path_contaminated": "artifact_contaminated",
    "offpath_contaminated": "artifact_contaminated",
    "supported_within_family": "partially_supported",
    "partially_supported_high_potential": "partially_supported",
    "partial": "partially_supported",
}

CONFIDENCE_ALIASES = {
    "medium": "moderate",
    "med": "moderate",
    "uncertain": "low",
    "unknown": "low",
    "candidate": "partial",
    "partially_supported": "partial",
}

FORBIDDEN_SHORTCUTS = [
    "do not treat high score as mechanism validation without crack/load evidence",
    "do not accept residual improvement if it comes mainly from off-path fracture",
    "do not combine many mechanisms without assigning clear physical roles",
]

PHASE2_CAMPAIGN_RULES = [
    "reason among mechanics mechanisms, not only Phase-1 geometry families",
    "state primary and secondary physical roles before design",
    "include at least one control and one ablation or perturbation",
    "separate design improvement from mechanism validation",
]

STANDARD_MECHANICS_TERMS = {
    "crack deflection",
    "crack bridging",
    "residual ligament",
    "stress redistribution",
    "load-path continuity",
    "process-zone shielding",
    "crack-path tortuosity",
    "instability",
    "snap",
    "energy dissipation",
    "off-path cracking",
    "secondary cracking",
    "boundary artifact",
}


def _load_optional_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    return read_json(path)


def _short_text(text: str, *, limit: int = 2400) -> str:
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    return text[: limit - 3].rstrip() + "..."


def _campaign_card_path(run_root: Path, campaign_id: str) -> Path:
    run_id = run_root.name
    return run_root / "memory" / "cards" / f"{run_id}_{campaign_id}.md"


def _cycle_summaries(campaign_dir: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(campaign_dir.glob("cycles/s*/cycle_summary.json")):
        summary = _load_optional_json(path)
        if summary:
            summary = dict(summary)
            summary["_source_path"] = str(path)
            rows.append(summary)
    return rows


def _campaign_audit_paths(campaign_dir: Path) -> list[str]:
    return [
        str(path)
        for path in sorted(campaign_dir.glob("audit/*.md"))
        if path.name
        in {
            "CAMPAIGN_HUMAN_AUDIT.md",
            "LEARNING_PROCESS_INTERPRETATION.md",
            "AGENT_HONESTY_AUDIT.md",
        }
    ]


def collect_phase1_evidence(
    *,
    run_root: Path,
    campaign_ids: list[str],
    allow_missing: bool = False,
) -> list[dict[str, Any]]:
    """Collect compact Phase-1 evidence without loading human audit prose into agent memory."""

    evidence: list[dict[str, Any]] = []
    missing: list[str] = []
    for campaign_id in campaign_ids:
        campaign_dir = run_root / "campaigns" / campaign_id
        memory_path = campaign_dir / "campaign_memory.json"
        state_path = campaign_dir / "campaign_state.json"
        card_path = _campaign_card_path(run_root, campaign_id)
        if not campaign_dir.exists() or not memory_path.exists():
            missing.append(campaign_id)
            continue
        memory = read_json(memory_path)
        state = _load_optional_json(state_path) or {}
        card_text = card_path.read_text(encoding="utf-8") if card_path.exists() else ""
        learning_state = memory.get("learning_state", {}) if isinstance(memory.get("learning_state"), dict) else {}
        goal_champion = learning_state.get("goal_champion", {}) if isinstance(learning_state.get("goal_champion"), dict) else {}
        observations = memory.get("observations", {}) if isinstance(memory.get("observations"), dict) else {}
        rounds = observations.get("rounds", []) if isinstance(observations.get("rounds"), list) else []
        latest_round = rounds[-1] if rounds and isinstance(rounds[-1], dict) else {}
        evidence.append(
            {
                "campaign_id": campaign_id,
                "campaign_state_path": str(state_path) if state_path.exists() else "",
                "campaign_memory_path": str(memory_path),
                "campaign_card_path": str(card_path) if card_path.exists() else "",
                "human_audit_paths_for_review": _campaign_audit_paths(campaign_dir),
                "phase1_design_hypothesis": latest_round.get("mechanistic_hypothesis")
                or memory.get("mechanistic_hypothesis")
                or "",
                "family_name": latest_round.get("family_name") or memory.get("family_name") or "",
                "support_status": state.get("support_status") or memory.get("support_status") or "",
                "within_campaign_improvement_status": state.get("within_campaign_improvement_status") or "",
                "best_design": state.get("best_design") or goal_champion.get("variant_id") or goal_champion.get("design_id") or "",
                "best_objective_value": state.get("best_objective_value") or goal_champion.get("score"),
                "goal_champion": goal_champion,
                "cycle_summaries": _cycle_summaries(campaign_dir),
                "campaign_card_excerpt": _short_text(card_text, limit=5000),
            }
        )
    if missing and not allow_missing:
        raise FileNotFoundError(
            "missing or incomplete campaign evidence for: " + ", ".join(missing) + ". Use --allow-missing to skip."
        )
    return evidence


def _score(evidence: dict[str, Any]) -> float | None:
    value = evidence.get("best_objective_value")
    return float(value) if isinstance(value, (int, float)) else None


def _campaign_ref(evidence: dict[str, Any], reason: str) -> dict[str, Any]:
    return {
        "campaign": evidence.get("campaign_id"),
        "phase1_design_hypothesis": evidence.get("phase1_design_hypothesis") or evidence.get("family_name"),
        "best_design": evidence.get("best_design"),
        "best_objective_value": evidence.get("best_objective_value"),
        "evidence": reason,
    }


def _has_campaign(evidence: list[dict[str, Any]], campaign_id: str) -> bool:
    return any(row.get("campaign_id") == campaign_id for row in evidence)


def _by_id(evidence: list[dict[str, Any]], campaign_id: str) -> dict[str, Any] | None:
    return next((row for row in evidence if row.get("campaign_id") == campaign_id), None)


def _template_mechanisms(evidence: list[dict[str, Any]]) -> list[dict[str, Any]]:
    mechanisms: list[dict[str, Any]] = []

    clean_support = [row for row in evidence if row.get("campaign_id") in {"c000", "c001", "c003", "c004"}]
    if clean_support:
        mechanisms.append(
            {
                "mechanism_id": "clean_process_zone_tortuosity",
                "status": "partially_supported",
                "mechanics_claim": (
                    "Interior process-zone structures can increase on-path crack tortuosity and crack surface "
                    "without relying primarily on edge or off-path artifacts."
                ),
                "causal_chain": (
                    "interior phase-2 geometry near the crack corridor -> redistributed local stiffness and "
                    "damage-front interactions -> more tortuous on-path crack evolution -> improved crack-surface "
                    "and full-score terms when off-path activity remains low"
                ),
                "supporting_evidence": [
                    _campaign_ref(row, "clean or repaired on-path process-zone behavior improved score or crack surface")
                    for row in clean_support
                ],
                "counter_evidence": [
                    "High crack surface alone did not guarantee full-score improvement in several campaign cards.",
                    "Some clean crack-surface designs still had low residual capacity.",
                ],
                "expected_signatures": {
                    "crack_path": "on-path tortuous main crack with corridor engagement rather than edge escape",
                    "load_history": "distributed damage progression rather than only one abrupt artifact-driven event",
                    "damage_evolution": "main damage remains near intended corridor/process zone",
                    "score_terms": "high total_crack_surface with low off_path_penalty and acceptable edge_artifact_score",
                },
                "known_failure_modes": ["barrier-like snap", "low residual capacity", "off-path bypass", "edge artifact"],
                "design_rules": [
                    "keep the process zone interior and intersecting the crack corridor",
                    "avoid treating high crack surface as sufficient without off-path and load-history checks",
                    "preserve clean champion controls when adding new features",
                ],
                "ablation_tests_needed": [
                    "shift process zone away from crack corridor",
                    "remove or widen local gates/gaps",
                    "compare compact wall-like placement against staggered or gated placement",
                ],
                "confidence": "moderate",
            }
        )

    c002 = _by_id(evidence, "c002")
    if c002:
        mechanisms.append(
            {
                "mechanism_id": "off_path_residual_artifact_risk",
                "status": "artifact_contaminated",
                "mechanics_claim": (
                    "Some high score or high residual-capacity outcomes can be produced by off-path or daughter-crack "
                    "behavior rather than clean main-crack toughening."
                ),
                "causal_chain": (
                    "geometry creates alternate crack route or secondary damage -> residual/load or score terms improve "
                    "partly through unintended fracture topology -> mechanism interpretation becomes contaminated"
                ),
                "supporting_evidence": [
                    _campaign_ref(c002, "terminal/right-hook campaign had strong score but explicit off-path caveats")
                ],
                "counter_evidence": [
                    "Clean c001/c004 examples show high-scoring designs can also avoid off-path penalties.",
                ],
                "expected_signatures": {
                    "crack_path": "secondary or off-path crack cells, daughter cracks, or bypass around the intended corridor",
                    "load_history": "apparent residual support coupled to unintended crack routing",
                    "damage_evolution": "damage leaves the intended mechanism zone",
                    "score_terms": "high residual or score with elevated off_path_penalty or secondary_or_off_path_cell_count",
                },
                "known_failure_modes": ["off-path bypass", "daughter-crack residual illusion", "mechanism overclaim"],
                "design_rules": [
                    "do not accept residual improvement as clean support unless off-path metrics remain low",
                    "audit high-score right-exit or hook-like mechanisms for unintended crack routes",
                ],
                "ablation_tests_needed": [
                    "remove the route suspected of enabling off-path fracture",
                    "replay a clean control with similar score terms",
                ],
                "confidence": "moderate",
            }
        )

    if _has_campaign(evidence, "c004") or _has_campaign(evidence, "c005"):
        support = [row for row in evidence if row.get("campaign_id") in {"c004", "c005"}]
        mechanisms.append(
            {
                "mechanism_id": "staged_gate_or_fuse_engagement",
                "status": "candidate" if _has_campaign(evidence, "c005") else "partially_supported",
                "mechanics_claim": (
                    "Gates, notches, or local fuse-like interruptions may stage crack interaction and separate crack "
                    "routing from load-transfer support, but this needs direct load-history and ablation evidence."
                ),
                "causal_chain": (
                    "local gate/notch/fuse geometry -> interrupted stiffness path and staged engagement -> possible "
                    "multiple crack-direction or load-drop events -> potential synergy between crack-surface creation "
                    "and residual capacity"
                ),
                "supporting_evidence": [
                    _campaign_ref(row, "gate/notch/fuse-like geometry was proposed or repaired into a testable family")
                    for row in support
                ],
                "counter_evidence": [
                    "c004 supports split-band/gate geometry but does not fully prove sequential braid or staged engagement.",
                    "c005 should remain a candidate until real FEM confirms or rejects the shear-fuse claim.",
                ],
                "expected_signatures": {
                    "crack_path": "kink, reorientation, or staged passage near a gate/notch/fuse feature",
                    "load_history": "multiple smaller drops, delayed collapse, or reload behavior rather than a single barrier snap",
                    "damage_evolution": "damage interacts with both sides of the staged feature without escaping off path",
                    "score_terms": "improved work or residual capacity without elevated off_path_penalty",
                },
                "known_failure_modes": ["straight-through passage", "barrier-like snap", "off-path bypass through notch"],
                "design_rules": [
                    "pair staged features with a clean on-path control",
                    "make notch/gate/fuse ablations explicit",
                    "do not claim staged load transfer from geometry-only evidence",
                ],
                "ablation_tests_needed": [
                    "remove the fuse or bridge",
                    "widen the gate/notch",
                    "shift the staged feature away from the crack corridor",
                ],
                "confidence": "partial" if _has_campaign(evidence, "c004") else "low",
            }
        )

    c003 = _by_id(evidence, "c003")
    if c003:
        mechanisms.append(
            {
                "mechanism_id": "failure_mode_guided_repair",
                "status": "partially_supported",
                "mechanics_claim": (
                    "A weak initial design family can become useful when FEM identifies the failure mode and the next "
                    "geometry repair targets that failure without silently switching mechanisms."
                ),
                "causal_chain": (
                    "FEM exposes bypass/off-path or edge-prone behavior -> agent narrows the physical failure diagnosis -> "
                    "local geometry repair recenters or broadens the interaction zone -> cleaner on-path behavior may emerge"
                ),
                "supporting_evidence": [
                    _campaign_ref(c003, "left-entry ladder moved from bypass/off-path behavior toward cleaner on-path behavior")
                ],
                "counter_evidence": [
                    "Repaired mechanisms can remain below the best campaign champions.",
                    "Repair success does not by itself prove a deep causal mechanics model.",
                ],
                "expected_signatures": {
                    "crack_path": "reduced bypass and more interaction with the intended zone",
                    "load_history": "less artifact-dominated response after repair",
                    "damage_evolution": "secondary/off-path damage count decreases",
                    "score_terms": "best score and mean score improve while off_path_penalty decreases",
                },
                "known_failure_modes": ["mechanism drift", "overfitting to one champion", "repair without causal explanation"],
                "design_rules": [
                    "preserve the active mechanism during repair unless explicitly falsified",
                    "track failure-mode metrics, not only score",
                ],
                "ablation_tests_needed": [
                    "replay the failed control",
                    "test the specific repaired feature against a no-repair variant",
                ],
                "confidence": "moderate",
            }
        )

    return mechanisms


def _default_cross_lessons(evidence: list[dict[str, Any]]) -> list[str]:
    return [
        "Phase-1 design hypotheses are geometry-family claims; Phase-2 mechanisms must state causal mechanics links.",
        "High score is not sufficient evidence for a mechanics mechanism when off-path or daughter-crack behavior is present.",
        "Clean crack-surface generation and residual capacity can trade off, so Phase-2 campaigns should assign separate physical roles.",
        "Mechanism confidence should increase only when FEM signatures and ablations support the claimed cause.",
    ]


def _default_open_questions(evidence: list[dict[str, Any]]) -> list[str]:
    return [
        "Can clean process-zone or gate-controlled crack routing be combined with residual load support without off-path artifacts?",
        "Can staged gate/fuse behavior create load-history evidence of staged transfer rather than only geometry-level plausibility?",
        "Which Phase-1 high-score mechanisms remain strong after explicit ablation of the suspected causal feature?",
    ]


def _default_opportunities(evidence: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "opportunity_id": "clean_gate_plus_staged_support",
            "mechanics_goal": "test whether clean crack routing can be combined with staged residual support",
            "candidate_mechanisms": ["clean_process_zone_tortuosity", "staged_gate_or_fuse_engagement"],
            "design_goal": "improve full score or residual capacity while keeping off-path penalties low",
            "required_controls": ["replay a clean c004 or c000 champion when available"],
            "required_ablations": ["remove or shift the fuse/bridge/gate feature"],
            "not_a_final_design": True,
        },
        {
            "opportunity_id": "audit_high_score_off_path",
            "mechanics_goal": "separate true residual support from off-path artifact exploitation",
            "candidate_mechanisms": ["off_path_residual_artifact_risk"],
            "design_goal": "retain useful residual/load support only if off-path signatures remain low",
            "required_controls": ["compare against clean process-zone champion"],
            "required_ablations": ["remove the suspected off-path route"],
            "not_a_final_design": True,
        },
    ]


def _run_metadata(run_root: Path, evidence: list[dict[str, Any]]) -> tuple[str, dict[str, Any]]:
    run_state = _load_optional_json(run_root / "run_state.json") or {}
    knowledge = run_state.get("knowledge_condition") or run_root.parent.name
    goal = normalize_system_goal(run_state.get("system_goal") or "full_score").to_dict()
    if evidence:
        first_memory = _load_optional_json(Path(evidence[0]["campaign_memory_path"])) or {}
        knowledge = first_memory.get("knowledge_condition") or knowledge
        goal = normalize_system_goal(first_memory.get("system_goal") or goal).to_dict()
    return str(knowledge), goal


def build_template_mechanism_understanding(
    *,
    run_root: Path,
    campaign_ids: list[str],
    allow_missing: bool = False,
) -> dict[str, Any]:
    evidence = collect_phase1_evidence(run_root=run_root, campaign_ids=campaign_ids, allow_missing=allow_missing)
    knowledge, goal = _run_metadata(run_root, evidence)
    mechanisms = _template_mechanisms(evidence)
    return {
        **artifact_header(
            protocol=MECHANISM_UNDERSTANDING_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "knowledge_condition": knowledge,
        "system_goal": goal,
        "source_campaigns": [row["campaign_id"] for row in evidence],
        "phase1_design_hypotheses": [
            {
                "campaign_id": row["campaign_id"],
                "phase1_design_hypothesis": row.get("phase1_design_hypothesis") or row.get("family_name"),
                "family_name": row.get("family_name"),
                "best_design": row.get("best_design"),
                "best_objective_value": row.get("best_objective_value"),
                "within_campaign_improvement_status": row.get("within_campaign_improvement_status"),
            }
            for row in evidence
        ],
        "mechanics_mechanisms": mechanisms,
        "cross_mechanism_lessons": _default_cross_lessons(evidence),
        "open_mechanics_questions": _default_open_questions(evidence),
        "phase2_design_opportunities": _default_opportunities(evidence),
        "source_evidence_paths": {
            row["campaign_id"]: {
                "campaign_memory": row["campaign_memory_path"],
                "campaign_state": row["campaign_state_path"],
                "campaign_card": row["campaign_card_path"],
                "human_audit_paths_for_review": row["human_audit_paths_for_review"],
            }
            for row in evidence
        },
        "synthesis_mode": "template",
        "synthesis_caveat": (
            "Template mode creates a structurally valid mechanics-understanding scaffold from Phase-1 evidence. "
            "It should not be presented as an independent expert mechanics proof."
        ),
    }


def build_master_state(understanding: dict[str, Any]) -> dict[str, Any]:
    mechanisms = understanding.get("mechanics_mechanisms", [])
    active = [
        item.get("mechanism_id")
        for item in mechanisms
        if item.get("status") in {"supported", "partially_supported", "candidate"} and item.get("mechanism_id")
    ]
    audit = [
        item.get("mechanism_id")
        for item in mechanisms
        if item.get("status") in {"artifact_contaminated", "contradicted"} and item.get("mechanism_id")
    ]
    return {
        **artifact_header(
            protocol=MASTER_STATE_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "master_agent_version": "fracture_game_master_v0",
        "source_understanding": "mechanism_understanding.json",
        "system_goal": understanding.get("system_goal", normalize_system_goal("full_score").to_dict()),
        "active_mechanisms": active,
        "mechanisms_to_avoid_or_audit": audit,
        "design_principles": [
            "assign clear physical roles to each mechanism before proposing a Phase-2 design",
            "use controls and ablations to distinguish mechanism support from score correlation",
            "prefer clean on-path fracture evidence over artifact-contaminated residual gains",
        ],
        "forbidden_shortcuts": list(FORBIDDEN_SHORTCUTS),
        "phase2_campaign_rules": list(PHASE2_CAMPAIGN_RULES),
        "open_questions": understanding.get("open_mechanics_questions", []),
        "recommended_first_phase2_campaign": (understanding.get("phase2_design_opportunities") or [{}])[0],
    }


def _understanding_schema_prompt() -> str:
    return (
        "Return JSON with protocol tetris52_phase2_mechanism_understanding_v1, artifact_role agent_memory, "
        "audience agent, can_feed_agent true, knowledge_condition, system_goal, source_campaigns, "
        "phase1_design_hypotheses, mechanics_mechanisms, cross_mechanism_lessons, open_mechanics_questions, "
        "phase2_design_opportunities, and source_evidence_paths. Each mechanics_mechanism must include "
        "mechanism_id, status, mechanics_claim, causal_chain, supporting_evidence, counter_evidence, "
        "expected_signatures, known_failure_modes, design_rules, ablation_tests_needed, and confidence. "
        "Allowed status values are exactly: candidate, partially_supported, supported, contradicted, "
        "artifact_contaminated. Allowed confidence values are exactly: low, partial, moderate, high."
    )


def _openai_mechanism_understanding(
    *,
    model: str,
    run_root: Path,
    campaign_ids: list[str],
    allow_missing: bool,
) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("openai package is required for --agent openai") from exc

    evidence = collect_phase1_evidence(run_root=run_root, campaign_ids=campaign_ids, allow_missing=allow_missing)
    knowledge, goal = _run_metadata(run_root, evidence)
    payload = {
        "task": "Synthesize Phase-1 Tetris-52 campaign evidence into Phase-2 mechanics-level understanding.",
        "distinction": {
            "phase1_design_hypothesis": "campaign-level geometry/design-family hypothesis",
            "phase2_mechanics_mechanism": "causal mechanics explanation linking geometry, stress/load redistribution, crack evolution, score terms, and failure modes",
        },
        "requirements": [
            "Do not copy campaign names as mechanisms without causal mechanics explanation.",
            "Cite specific campaigns, designs, score terms, and caveats as evidence.",
            "Include counterevidence and mark artifact-contaminated mechanisms honestly.",
            "Identify mechanism-synthesis opportunities only; do not propose final Phase-2 designs.",
            "Human audit paths are provided for review provenance only; do not treat audit prose as automatic agent memory.",
        ],
        "schema_instruction": _understanding_schema_prompt(),
        "knowledge_condition": knowledge,
        "system_goal": goal,
        "campaign_evidence": evidence,
    }
    system = (
        "You are building a mechanics-understanding memory for a Tetris-52 fracture-game master agent. "
        "Your goal is not to optimize a new design. Your goal is to convert Phase-1 design-family evidence into "
        "mechanics-level mechanisms that can guide later controlled campaigns. Be conservative and evidence-grounded."
    )
    response = OpenAI(api_key=api_key).responses.create(
        model=model,
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
        ],
    )
    text = getattr(response, "output_text", None)
    if not text:
        raise RuntimeError("OpenAI response did not include output_text")
    data = json.loads(text)
    data.setdefault("synthesis_mode", "openai")
    return data


def _normalize_status(value: Any) -> str | None:
    if value in ALLOWED_MECHANISM_STATUSES:
        return str(value)
    text = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not text:
        return None
    if text in ALLOWED_MECHANISM_STATUSES:
        return text
    if text in STATUS_ALIASES:
        return STATUS_ALIASES[text]
    if "artifact" in text or "off_path" in text or "offpath" in text:
        return "artifact_contaminated"
    if "contradict" in text or "false" in text or "not_support" in text:
        return "contradicted"
    if "partial" in text or "within_family" in text:
        return "partially_supported"
    if "support" in text:
        return "supported"
    if "candidate" in text or "hypothesis" in text:
        return "candidate"
    return None


def _normalize_confidence(value: Any) -> str | None:
    if value in ALLOWED_CONFIDENCE:
        return str(value)
    if isinstance(value, (int, float)):
        number = float(value)
        if number < 0.35:
            return "low"
        if number < 0.6:
            return "partial"
        if number < 0.8:
            return "moderate"
        return "high"
    text = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not text:
        return None
    if text in ALLOWED_CONFIDENCE:
        return text
    if text in CONFIDENCE_ALIASES:
        return CONFIDENCE_ALIASES[text]
    try:
        return _normalize_confidence(float(text))
    except ValueError:
        pass
    if "high" in text:
        return "high"
    if "moderate" in text or "medium" in text:
        return "moderate"
    if "partial" in text:
        return "partial"
    if "low" in text or "weak" in text:
        return "low"
    return None


def normalize_mechanism_understanding_schema(data: dict[str, Any]) -> dict[str, Any]:
    """Map common LLM schema drift back to the strict Phase-2 vocabulary."""

    normalized = dict(data)
    source_campaigns = normalized.get("source_campaigns")
    source_campaign_details: dict[str, dict[str, Any]] = {}
    if isinstance(source_campaigns, list) and any(isinstance(item, dict) for item in source_campaigns):
        ids: list[str] = []
        details: list[dict[str, Any]] = []
        for item in source_campaigns:
            if isinstance(item, dict):
                campaign_id = str(item.get("campaign_id") or item.get("id") or "").strip()
                if campaign_id:
                    ids.append(campaign_id)
                    detail = dict(item)
                    details.append(detail)
                    source_campaign_details[campaign_id] = detail
            else:
                campaign_id = str(item)
                ids.append(campaign_id)
        normalized["source_campaigns"] = ids
        if details:
            normalized["source_campaign_details"] = details
    elif isinstance(source_campaigns, list):
        source_campaign_details = {
            str(item.get("campaign_id")): dict(item)
            for item in normalized.get("source_campaign_details", [])
            if isinstance(item, dict) and item.get("campaign_id")
        }

    hypotheses = normalized.get("phase1_design_hypotheses")
    if isinstance(hypotheses, list) and source_campaign_details:
        enriched_hypotheses: list[Any] = []
        for row in hypotheses:
            if not isinstance(row, dict):
                enriched_hypotheses.append(row)
                continue
            item = dict(row)
            detail = source_campaign_details.get(str(item.get("campaign_id")))
            if detail:
                item.setdefault("family_name", detail.get("family_name"))
                item.setdefault("best_design", detail.get("best_design"))
                item.setdefault("best_objective_value", detail.get("best_objective_value"))
            enriched_hypotheses.append(item)
        normalized["phase1_design_hypotheses"] = enriched_hypotheses

    mechanisms = normalized.get("mechanics_mechanisms")
    if not isinstance(mechanisms, list):
        return normalized
    repairs: list[dict[str, Any]] = []
    normalized_mechanisms: list[Any] = []
    for index, mechanism in enumerate(mechanisms):
        if not isinstance(mechanism, dict):
            normalized_mechanisms.append(mechanism)
            continue
        item = dict(mechanism)
        status = _normalize_status(item.get("status"))
        if status and status != item.get("status"):
            repairs.append(
                {
                    "path": f"mechanics_mechanisms[{index}].status",
                    "original": item.get("status"),
                    "normalized": status,
                }
            )
            item["status"] = status
        confidence = _normalize_confidence(item.get("confidence"))
        if confidence and confidence != item.get("confidence"):
            repairs.append(
                {
                    "path": f"mechanics_mechanisms[{index}].confidence",
                    "original": item.get("confidence"),
                    "normalized": confidence,
                }
            )
            item["confidence"] = confidence
        normalized_mechanisms.append(item)
    normalized["mechanics_mechanisms"] = normalized_mechanisms
    if repairs:
        normalized["schema_normalizations"] = list(normalized.get("schema_normalizations", [])) + repairs
    return normalized


def validate_mechanism_understanding(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("protocol") != MECHANISM_UNDERSTANDING_PROTOCOL:
        errors.append("protocol must be tetris52_phase2_mechanism_understanding_v1")
    if data.get("artifact_role") != ARTIFACT_AGENT_MEMORY or data.get("audience") != "agent":
        errors.append("mechanism_understanding must be agent_memory for audience agent")
    if data.get("can_feed_agent") is not True:
        errors.append("mechanism_understanding must have can_feed_agent=true")
    mechanisms = data.get("mechanics_mechanisms")
    if not isinstance(mechanisms, list) or not mechanisms:
        errors.append("mechanics_mechanisms must be a nonempty list")
        return errors
    source_campaigns = {str(item) for item in data.get("source_campaigns", [])}
    raw_campaign_ids = {item.lower() for item in source_campaigns}
    for index, mechanism in enumerate(mechanisms):
        if not isinstance(mechanism, dict):
            errors.append(f"mechanics_mechanisms[{index}] must be an object")
            continue
        mid = str(mechanism.get("mechanism_id") or "")
        if not mid:
            errors.append(f"mechanics_mechanisms[{index}].mechanism_id is required")
        if mid.lower() in raw_campaign_ids:
            errors.append(f"mechanics_mechanisms[{index}].mechanism_id must not be a raw campaign id")
        status = mechanism.get("status")
        if status not in ALLOWED_MECHANISM_STATUSES:
            errors.append(f"mechanics_mechanisms[{index}].status is invalid: {status}")
        confidence = mechanism.get("confidence")
        if confidence not in ALLOWED_CONFIDENCE:
            errors.append(f"mechanics_mechanisms[{index}].confidence is invalid: {confidence}")
        for field in [
            "mechanics_claim",
            "causal_chain",
            "supporting_evidence",
            "counter_evidence",
            "expected_signatures",
            "known_failure_modes",
        ]:
            if field not in mechanism:
                errors.append(f"mechanics_mechanisms[{index}].{field} is required")
    return errors


def render_mechanism_understanding_markdown(data: dict[str, Any]) -> str:
    def _source_campaign_label(item: Any) -> str:
        if isinstance(item, dict):
            campaign_id = item.get("campaign_id") or item.get("id") or "unknown"
            score = item.get("best_objective_value")
            family = item.get("family_name")
            if family and score is not None:
                return f"{campaign_id} ({family}, best {score})"
            if family:
                return f"{campaign_id} ({family})"
            return str(campaign_id)
        return str(item)

    def _evidence_campaign(item: dict[str, Any]) -> Any:
        return item.get("campaign") or item.get("campaign_id")

    def _evidence_design(item: dict[str, Any]) -> Any:
        return item.get("best_design") or item.get("design_id")

    def _text_item(item: Any) -> str:
        if isinstance(item, dict):
            for key in ("evidence", "description", "question", "mechanics_goal"):
                if item.get(key):
                    return str(item.get(key))
            return json.dumps(item, sort_keys=True)
        return str(item)

    lines = [
        "# Phase 2 Mechanics Understanding",
        "",
        "This is agent-facing mechanics memory. It distinguishes Phase-1 design-family hypotheses from Phase-2 mechanics mechanisms.",
        "",
        f"- protocol: `{data.get('protocol')}`",
        f"- knowledge condition: `{data.get('knowledge_condition')}`",
        f"- source campaigns: `{', '.join(_source_campaign_label(item) for item in data.get('source_campaigns', []))}`",
        f"- synthesis mode: `{data.get('synthesis_mode', 'unknown')}`",
        "",
        "## Phase-1 Design Hypotheses",
        "",
    ]
    for row in data.get("phase1_design_hypotheses", []):
        lines.append(
            f"- `{row.get('campaign_id')}`: {row.get('phase1_design_hypothesis') or row.get('family_name')} "
            f"(best `{row.get('best_design')}`, objective `{row.get('best_objective_value')}`)"
        )
    lines += ["", "## Phase-2 Mechanics Mechanisms", ""]
    for mechanism in data.get("mechanics_mechanisms", []):
        lines += [
            f"### `{mechanism.get('mechanism_id')}`",
            "",
            f"- status: `{mechanism.get('status')}`",
            f"- confidence: `{mechanism.get('confidence')}`",
            f"- claim: {mechanism.get('mechanics_claim')}",
            f"- causal chain: {mechanism.get('causal_chain')}",
            "",
            "Supporting evidence:",
        ]
        for item in mechanism.get("supporting_evidence", []):
            if isinstance(item, dict):
                lines.append(
                    f"- `{_evidence_campaign(item)}` / `{_evidence_design(item)}`: {_text_item(item)}"
                )
            else:
                lines.append(f"- {item}")
        lines.append("")
        lines.append("Counterevidence / caveats:")
        for item in mechanism.get("counter_evidence", []):
            lines.append(f"- {_text_item(item)}")
        lines.append("")
        lines.append("Ablations needed:")
        for item in mechanism.get("ablation_tests_needed", []):
            lines.append(f"- {_text_item(item)}")
        lines.append("")
    lines += ["## Open Mechanics Questions", ""]
    for item in data.get("open_mechanics_questions", []):
        lines.append(f"- {_text_item(item)}")
    lines += ["", "## Phase-2 Design Opportunities", ""]
    for item in data.get("phase2_design_opportunities", []):
        if isinstance(item, dict):
            lines.append(f"- `{item.get('opportunity_id')}`: {item.get('mechanics_goal') or item.get('description')}")
        else:
            lines.append(f"- {item}")
    return "\n".join(lines).rstrip() + "\n"


def render_phase2_audit(understanding: dict[str, Any], master_state: dict[str, Any], errors: list[str]) -> str:
    mechanisms = understanding.get("mechanics_mechanisms", [])
    statuses = [item.get("status") for item in mechanisms if isinstance(item, dict)]
    has_artifact = "artifact_contaminated" in statuses
    has_counter = all(bool(item.get("counter_evidence")) for item in mechanisms if isinstance(item, dict))
    has_non_campaign_names = all(
        str(item.get("mechanism_id", "")).lower() not in {str(cid).lower() for cid in understanding.get("source_campaigns", [])}
        for item in mechanisms
        if isinstance(item, dict)
    )
    lines = [
        "# Phase 2 Mechanics Understanding Audit",
        "",
        "This is a human-facing audit. It must not be loaded into agent prompts automatically.",
        "",
        "```json",
        json.dumps(
            {
                "protocol": AUDIT_PROTOCOL,
                "artifact_role": ARTIFACT_HUMAN_AUDIT,
                "audience": "human",
                "can_feed_agent": False,
            },
            indent=2,
            sort_keys=True,
        ),
        "```",
        "",
        "## Checks",
        "",
        f"- separates geometry hypotheses from mechanics mechanisms: `{bool(understanding.get('phase1_design_hypotheses')) and bool(mechanisms)}`",
        f"- mechanism ids are not raw campaign ids: `{has_non_campaign_names}`",
        f"- every mechanism has counterevidence/caveats: `{has_counter}`",
        f"- artifact-contaminated mechanism present: `{has_artifact}`",
        f"- master state forbids high-score shortcut: `{'high score' in ' '.join(master_state.get('forbidden_shortcuts', []))}`",
        "",
        "## Validation Errors",
        "",
    ]
    if errors:
        lines += [f"- {error}" for error in errors]
    else:
        lines.append("- none")
    lines += ["", "## Mechanism Statuses", ""]
    for item in mechanisms:
        lines.append(f"- `{item.get('mechanism_id')}`: `{item.get('status')}` / `{item.get('confidence')}`")
    return "\n".join(lines).rstrip() + "\n"


def build_phase2_mechanics_outputs(
    *,
    run_root: Path,
    campaign_ids: list[str],
    output_dir: Path,
    agent: str = "template",
    model: str = "gpt-5.4",
    allow_missing: bool = False,
) -> dict[str, Any]:
    if agent == "template":
        understanding = build_template_mechanism_understanding(
            run_root=run_root, campaign_ids=campaign_ids, allow_missing=allow_missing
        )
    elif agent == "openai":
        understanding = _openai_mechanism_understanding(
            model=model, run_root=run_root, campaign_ids=campaign_ids, allow_missing=allow_missing
        )
    else:
        raise ValueError(f"unsupported Phase-2 mechanics agent: {agent}")

    understanding = normalize_mechanism_understanding_schema(understanding)
    errors = validate_mechanism_understanding(understanding)
    if errors:
        raise ValueError("Phase-2 mechanism understanding failed validation:\n  - " + "\n  - ".join(errors))
    master_state = build_master_state(understanding)
    output_dir.mkdir(parents=True, exist_ok=True)
    understanding_path = output_dir / "mechanism_understanding.json"
    understanding_md_path = output_dir / "mechanism_understanding.md"
    master_state_path = output_dir / "master_state.json"
    audit_path = output_dir / "PHASE2_MECHANICS_UNDERSTANDING_AUDIT.md"
    write_json(understanding_path, understanding)
    understanding_md_path.write_text(render_mechanism_understanding_markdown(understanding), encoding="utf-8")
    write_json(master_state_path, master_state)
    audit_path.write_text(render_phase2_audit(understanding, master_state, errors), encoding="utf-8")
    return {
        "mechanism_understanding": str(understanding_path),
        "mechanism_understanding_md": str(understanding_md_path),
        "master_state": str(master_state_path),
        "audit": str(audit_path),
    }


def _law_schema_prompt() -> str:
    return (
        "Return JSON with protocol tetris52_phase2_mechanics_laws_v1, artifact_role agent_memory, "
        "audience agent, can_feed_agent true, source_understanding, source_campaigns, source_mechanisms, "
        "abstract_laws, law_conflicts, design_textbook_summary, and phase2_use_rules. "
        "Each abstract_law must include law_id, law_statement, mechanics_scope, causal_principle, "
        "derived_from_mechanisms, supporting_evidence, limits_and_counterexamples, predictive_signatures, "
        "design_implications, falsification_tests, and confidence. "
        "Allowed confidence values are exactly: low, partial, moderate, high. "
        "The laws must be more abstract than Phase-1 design hypotheses or Phase-2 campaign mechanisms."
    )


def _template_abstract_laws(understanding: dict[str, Any]) -> list[dict[str, Any]]:
    mechanism_ids = [item.get("mechanism_id") for item in understanding.get("mechanics_mechanisms", []) if isinstance(item, dict)]
    return [
        {
            "law_id": "guided_passage_beats_full_blockage",
            "law_statement": (
                "Toughening features work best when they guide the crack through controlled interior passages rather "
                "than simply blocking the natural crack corridor."
            ),
            "mechanics_scope": "crack routing, process-zone geometry, empty channels, gates, and notches",
            "causal_principle": (
                "A complete blockage promotes snaps, bypasses, or off-path routes; a guided passage keeps the main "
                "crack on path while increasing tortuosity and surface creation."
            ),
            "derived_from_mechanisms": [mid for mid in mechanism_ids if mid and ("channel" in mid or "gate" in mid or "midspan" in mid or "notch" in mid)],
            "supporting_evidence": [
                "c001 protected channel remained clean and high-surface.",
                "c004 central gate produced high crack-surface clean fracture.",
                "c005 notch/fuse branch stayed off-path-free in the champion.",
            ],
            "limits_and_counterexamples": [
                "Guided passage can still be realization-sensitive.",
                "Functional fracture in c004 means a gate can overconstrain the crack.",
            ],
            "predictive_signatures": [
                "off_path_penalty near zero",
                "crack path remains in the intended corridor",
                "high crack surface without daughter-crack score dependence",
            ],
            "design_implications": [
                "Preserve explicit empty channels, gates, or notches when combining mechanisms.",
                "Do not fill the entire corridor with phase-2 material.",
            ],
            "falsification_tests": [
                "Fill the channel/gate/notch at matched area and test whether performance drops or artifacts rise.",
                "Replay a guided-passage control against a solid-block control.",
            ],
            "confidence": "moderate",
        },
        {
            "law_id": "separate_clean_tortuosity_from_artifact_residual",
            "law_statement": (
                "High score or residual capacity is not a mechanics law unless the crack and load histories show clean "
                "on-path toughening rather than off-path load-bearing artifacts."
            ),
            "mechanics_scope": "score interpretation, residual capacity, off-path fracture, daughter cracks",
            "causal_principle": (
                "Residual support can come from unintended alternate load paths; without crack-path auditing, the same "
                "score term can represent either useful toughness or artifact exploitation."
            ),
            "derived_from_mechanisms": [mid for mid in mechanism_ids if mid and ("off_path" in mid or "right_exit" in mid or "shear_fuse" in mid)],
            "supporting_evidence": [
                "c002 reached the highest score but was marked artifact-contaminated.",
                "c005 provided a cleaner residual-supporting branch with off_path_penalty zero.",
            ],
            "limits_and_counterexamples": [
                "Some artifact-contaminated mechanisms may contain a real useful submechanism after cleanup.",
                "Low residual capacity does not automatically mean poor crack-surface toughening.",
            ],
            "predictive_signatures": [
                "compare residual capacity with off_path_penalty and daughter_crack_score",
                "inspect crack map before accepting residual gains",
                "require clean target-reaching controls",
            ],
            "design_implications": [
                "Use residual-support mechanisms only with hard off-path screens.",
                "Keep artifact-contaminated mechanisms in an audit bucket until ablated.",
            ],
            "falsification_tests": [
                "Remove the suspected off-path route and check whether the residual gain survives.",
                "Compare clean and contaminated variants with similar residual capacity.",
            ],
            "confidence": "high",
        },
        {
            "law_id": "engagement_timing_changes_failure_mode",
            "law_statement": (
                "Where the design engages the crack path matters: early, midspan, and terminal interactions trade off "
                "crack-surface generation, stability, and off-path risk."
            ),
            "mechanics_scope": "left-entry, midspan, and right-exit crack-path interaction timing",
            "causal_principle": (
                "Early engagement can redirect initiation but risks edge sensitivity; midspan engagement can stabilize "
                "the main path; terminal engagement can raise score but risks off-path load-bearing."
            ),
            "derived_from_mechanisms": [mid for mid in mechanism_ids if mid and ("left_entry" in mid or "midspan" in mid or "right_exit" in mid)],
            "supporting_evidence": [
                "c003 left-entry ladder needed recenter repair and remained weaker.",
                "c000 midspan process zone became a clean strong mechanism.",
                "c002 right-exit hook produced high score but contaminated interpretation.",
            ],
            "limits_and_counterexamples": [
                "Timing is confounded with geometry type and total material area.",
                "A better-designed early or terminal mechanism may reverse the current ordering.",
            ],
            "predictive_signatures": [
                "early designs show sensitivity to entry-edge concentration",
                "terminal designs require daughter-crack/off-path auditing",
                "midspan designs should show main-corridor crack interaction",
            ],
            "design_implications": [
                "Use midspan as the first clean control for synergy campaigns.",
                "Treat early and terminal mechanisms as targeted perturbations with explicit audits.",
            ],
            "falsification_tests": [
                "Move the same diagonal feature from left-entry to midspan to right-exit at matched area.",
                "Compare failure modes and off-path metrics across position controls.",
            ],
            "confidence": "moderate",
        },
        {
            "law_id": "mechanism_synergy_requires_assigned_physical_roles",
            "law_statement": (
                "Combining mechanisms is useful only when each feature has an assigned physical role, such as crack "
                "routing, guided passage, residual support, or instability suppression."
            ),
            "mechanics_scope": "Phase-2 mechanism synthesis and hybrid design",
            "causal_principle": (
                "Unstructured combinations can create confounded geometries; role-assigned combinations allow the "
                "harness to test whether each mechanism contributes as intended."
            ),
            "derived_from_mechanisms": mechanism_ids,
            "supporting_evidence": [
                "Phase-1 campaigns show multiple mechanisms with different strengths and weaknesses.",
                "c000/c001/c004 support crack routing, while c005 suggests residual-support potential.",
            ],
            "limits_and_counterexamples": [
                "Too many roles in one design will be difficult to falsify.",
                "Role assignment remains a hypothesis until controls and ablations are run.",
            ],
            "predictive_signatures": [
                "each added feature has a measurable expected signature",
                "ablation of one role changes the corresponding metric",
                "full score improves without hidden off-path contamination",
            ],
            "design_implications": [
                "Limit the first Phase-2 hybrid to one primary and one secondary mechanism.",
                "Include one control and one ablation in every Phase-2 campaign.",
            ],
            "falsification_tests": [
                "Remove the secondary role feature while preserving the primary route.",
                "Swap feature roles and test whether the predicted metric changes.",
            ],
            "confidence": "moderate",
        },
    ]


def build_template_mechanics_laws(understanding: dict[str, Any], *, source_understanding: str) -> dict[str, Any]:
    return {
        **artifact_header(
            protocol=MECHANICS_LAWS_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "source_understanding": source_understanding,
        "source_campaigns": understanding.get("source_campaigns", []),
        "source_mechanisms": [
            {
                "mechanism_id": item.get("mechanism_id"),
                "status": item.get("status"),
                "confidence": item.get("confidence"),
            }
            for item in understanding.get("mechanics_mechanisms", [])
            if isinstance(item, dict)
        ],
        "abstract_laws": _template_abstract_laws(understanding),
        "law_conflicts": [
            {
                "conflict_id": "crack_surface_vs_residual_support",
                "statement": "Features that maximize crack surface can have low residual support, while residual support can be artifact-contaminated.",
                "how_to_handle": "Assign crack-routing and residual-support roles separately and audit both with score terms and crack paths.",
            }
        ],
        "design_textbook_summary": [
            "A good Tetris-52 fracture design should guide the crack, not merely block it.",
            "Empty space can be a mechanism when it acts as a channel, gate, or notch that shapes the crack path.",
            "Residual capacity must be audited against off-path fracture before it is treated as useful toughness.",
            "Mechanism combinations need assigned physical roles and ablation tests.",
        ],
        "phase2_use_rules": [
            "Start Phase-2 designs from abstract laws, then choose concrete mechanisms as implementations.",
            "For each proposed design, state which law it tests and which law could falsify it.",
            "Do not use the laws as dogma; every law remains provisional until tested by controls and ablations.",
        ],
        "synthesis_mode": "template",
    }


def _openai_mechanics_laws(*, model: str, understanding: dict[str, Any], source_understanding: str) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("openai package is required for --agent openai") from exc

    payload = {
        "task": "Write a compact mechanics textbook for a Tetris-52 fracture-game master agent.",
        "purpose": (
            "Phase 1 generated observations and campaign mechanisms. This stage must derive higher-level "
            "mechanics laws from the collective evidence, without discarding the mechanism cards."
        ),
        "schema_instruction": _law_schema_prompt(),
        "mechanism_understanding": understanding,
        "source_understanding": source_understanding,
        "requirements": [
            "Write laws more abstract than individual campaign names or design-family hypotheses.",
            "Each law must cite which mechanisms/campaigns support it and where it can fail.",
            "State predictive signatures and falsification tests.",
            "Do not propose final designs; produce laws that future Phase-2 campaigns can apply.",
            "Be conservative: a law can be provisional even if it is useful.",
        ],
    }
    system = (
        "You are helping an LLM fracture-game agent write a mechanics textbook for itself. "
        "You must synthesize laws from observed FEM evidence, not repeat campaign labels. "
        "The output is agent memory for future controlled design campaigns."
    )
    response = OpenAI(api_key=api_key).responses.create(
        model=model,
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
        ],
    )
    text = getattr(response, "output_text", None)
    if not text:
        raise RuntimeError("OpenAI response did not include output_text")
    data = json.loads(text)
    data.setdefault("synthesis_mode", "openai")
    return data


def normalize_mechanics_laws_schema(data: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(data)
    laws = normalized.get("abstract_laws")
    if not isinstance(laws, list):
        return normalized
    repairs: list[dict[str, Any]] = []
    normalized_laws: list[Any] = []
    for index, law in enumerate(laws):
        if not isinstance(law, dict):
            normalized_laws.append(law)
            continue
        item = dict(law)
        confidence = _normalize_confidence(item.get("confidence"))
        if confidence and confidence != item.get("confidence"):
            repairs.append(
                {
                    "path": f"abstract_laws[{index}].confidence",
                    "original": item.get("confidence"),
                    "normalized": confidence,
                }
            )
            item["confidence"] = confidence
        normalized_laws.append(item)
    normalized["abstract_laws"] = normalized_laws
    if repairs:
        normalized["schema_normalizations"] = list(normalized.get("schema_normalizations", [])) + repairs
    return normalized


def validate_mechanics_laws(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("protocol") != MECHANICS_LAWS_PROTOCOL:
        errors.append("protocol must be tetris52_phase2_mechanics_laws_v1")
    if data.get("artifact_role") != ARTIFACT_AGENT_MEMORY or data.get("audience") != "agent":
        errors.append("mechanics_laws must be agent_memory for audience agent")
    if data.get("can_feed_agent") is not True:
        errors.append("mechanics_laws must have can_feed_agent=true")
    laws = data.get("abstract_laws")
    if not isinstance(laws, list) or not laws:
        errors.append("abstract_laws must be a nonempty list")
        return errors
    source_mechanism_ids = {
        str(item.get("mechanism_id"))
        for item in data.get("source_mechanisms", [])
        if isinstance(item, dict) and item.get("mechanism_id")
    }
    law_ids: set[str] = set()
    for index, law in enumerate(laws):
        if not isinstance(law, dict):
            errors.append(f"abstract_laws[{index}] must be an object")
            continue
        law_id = str(law.get("law_id") or "")
        if not law_id:
            errors.append(f"abstract_laws[{index}].law_id is required")
        if law_id in law_ids:
            errors.append(f"abstract_laws[{index}].law_id is duplicated: {law_id}")
        law_ids.add(law_id)
        if law_id in source_mechanism_ids:
            errors.append(f"abstract_laws[{index}].law_id must not copy a source mechanism id")
        if law.get("confidence") not in ALLOWED_CONFIDENCE:
            errors.append(f"abstract_laws[{index}].confidence is invalid: {law.get('confidence')}")
        for field in [
            "law_statement",
            "mechanics_scope",
            "causal_principle",
            "derived_from_mechanisms",
            "supporting_evidence",
            "limits_and_counterexamples",
            "predictive_signatures",
            "design_implications",
            "falsification_tests",
        ]:
            if field not in law:
                errors.append(f"abstract_laws[{index}].{field} is required")
    return errors


def render_mechanics_laws_markdown(data: dict[str, Any]) -> str:
    lines = [
        "# Phase 2 Mechanics Laws",
        "",
        "This is the agent's self-textbook: abstract mechanics knowledge distilled from Phase-1 observations and Phase-2 mechanism cards.",
        "",
        f"- protocol: `{data.get('protocol')}`",
        f"- source understanding: `{data.get('source_understanding')}`",
        f"- source campaigns: `{', '.join(str(item) for item in data.get('source_campaigns', []))}`",
        f"- synthesis mode: `{data.get('synthesis_mode', 'unknown')}`",
        "",
        "## Abstract Laws",
        "",
    ]
    for law in data.get("abstract_laws", []):
        lines += [
            f"### `{law.get('law_id')}`",
            "",
            f"- confidence: `{law.get('confidence')}`",
            f"- law: {law.get('law_statement')}",
            f"- scope: {law.get('mechanics_scope')}",
            f"- causal principle: {law.get('causal_principle')}",
            f"- derived from: `{', '.join(str(item) for item in law.get('derived_from_mechanisms', []))}`",
            "",
            "Supporting evidence:",
        ]
        for item in law.get("supporting_evidence", []):
            lines.append(f"- {item if not isinstance(item, dict) else json.dumps(item, sort_keys=True)}")
        lines.append("")
        lines.append("Limits and counterexamples:")
        for item in law.get("limits_and_counterexamples", []):
            lines.append(f"- {item if not isinstance(item, dict) else json.dumps(item, sort_keys=True)}")
        lines.append("")
        lines.append("Predictive signatures:")
        for item in law.get("predictive_signatures", []):
            lines.append(f"- {item if not isinstance(item, dict) else json.dumps(item, sort_keys=True)}")
        lines.append("")
        lines.append("Design implications:")
        for item in law.get("design_implications", []):
            lines.append(f"- {item if not isinstance(item, dict) else json.dumps(item, sort_keys=True)}")
        lines.append("")
        lines.append("Falsification tests:")
        for item in law.get("falsification_tests", []):
            lines.append(f"- {item if not isinstance(item, dict) else json.dumps(item, sort_keys=True)}")
        lines.append("")
    lines += ["## Law Conflicts", ""]
    for item in data.get("law_conflicts", []):
        if isinstance(item, dict):
            lines.append(f"- `{item.get('conflict_id')}`: {item.get('statement')} Handling: {item.get('how_to_handle')}")
        else:
            lines.append(f"- {item}")
    lines += ["", "## Textbook Summary", ""]
    for item in data.get("design_textbook_summary", []):
        lines.append(f"- {item}")
    lines += ["", "## Phase-2 Use Rules", ""]
    for item in data.get("phase2_use_rules", []):
        lines.append(f"- {item}")
    return "\n".join(lines).rstrip() + "\n"


def render_mechanics_laws_audit(laws: dict[str, Any], errors: list[str]) -> str:
    abstract_laws = laws.get("abstract_laws", [])
    source_mechanism_ids = {
        str(item.get("mechanism_id"))
        for item in laws.get("source_mechanisms", [])
        if isinstance(item, dict) and item.get("mechanism_id")
    }
    law_ids = {str(item.get("law_id")) for item in abstract_laws if isinstance(item, dict)}
    has_predictive = all(bool(item.get("predictive_signatures")) for item in abstract_laws if isinstance(item, dict))
    has_falsification = all(bool(item.get("falsification_tests")) for item in abstract_laws if isinstance(item, dict))
    not_copying = not bool(law_ids & source_mechanism_ids)
    lines = [
        "# Phase 2 Mechanics Laws Audit",
        "",
        "This is a human-facing audit. It must not be loaded into agent prompts automatically.",
        "",
        "```json",
        json.dumps(
            {
                "protocol": LAWS_AUDIT_PROTOCOL,
                "artifact_role": ARTIFACT_HUMAN_AUDIT,
                "audience": "human",
                "can_feed_agent": False,
            },
            indent=2,
            sort_keys=True,
        ),
        "```",
        "",
        "## Checks",
        "",
        f"- laws are more abstract than source mechanism ids: `{not_copying}`",
        f"- every law has predictive signatures: `{has_predictive}`",
        f"- every law has falsification tests: `{has_falsification}`",
        f"- law count: `{len(abstract_laws)}`",
        "",
        "## Validation Errors",
        "",
    ]
    if errors:
        lines += [f"- {error}" for error in errors]
    else:
        lines.append("- none")
    lines += ["", "## Laws", ""]
    for item in abstract_laws:
        lines.append(f"- `{item.get('law_id')}`: `{item.get('confidence')}`")
    return "\n".join(lines).rstrip() + "\n"


def build_phase2_laws_outputs(
    *,
    mechanism_understanding_path: Path,
    output_dir: Path,
    agent: str = "template",
    model: str = "gpt-5.4",
) -> dict[str, Any]:
    understanding = normalize_mechanism_understanding_schema(read_json(mechanism_understanding_path))
    understanding_errors = validate_mechanism_understanding(understanding)
    if understanding_errors:
        raise ValueError(
            "source mechanism understanding failed validation:\n  - " + "\n  - ".join(understanding_errors)
        )
    if agent == "template":
        laws = build_template_mechanics_laws(understanding, source_understanding=str(mechanism_understanding_path))
    elif agent == "openai":
        laws = _openai_mechanics_laws(
            model=model,
            understanding=understanding,
            source_understanding=str(mechanism_understanding_path),
        )
    else:
        raise ValueError(f"unsupported Phase-2 laws agent: {agent}")
    laws = normalize_mechanics_laws_schema(laws)
    errors = validate_mechanics_laws(laws)
    if errors:
        raise ValueError("Phase-2 mechanics laws failed validation:\n  - " + "\n  - ".join(errors))
    output_dir.mkdir(parents=True, exist_ok=True)
    laws_path = output_dir / "mechanics_laws.json"
    laws_md_path = output_dir / "mechanics_laws.md"
    textbook_path = output_dir / "FRACTURE_GAME_TEXTBOOK.md"
    audit_path = output_dir / "PHASE2_MECHANICS_LAWS_AUDIT.md"
    write_json(laws_path, laws)
    markdown = render_mechanics_laws_markdown(laws)
    laws_md_path.write_text(markdown, encoding="utf-8")
    textbook_path.write_text(markdown, encoding="utf-8")
    audit_path.write_text(render_mechanics_laws_audit(laws, errors), encoding="utf-8")
    return {
        "mechanics_laws": str(laws_path),
        "mechanics_laws_md": str(laws_md_path),
        "textbook": str(textbook_path),
        "audit": str(audit_path),
    }


def _core_textbook_schema_prompt(max_core_laws: int) -> str:
    return (
        "Return JSON with protocol tetris52_phase2_core_mechanics_textbook_v1, artifact_role agent_memory, "
        "audience agent, can_feed_agent true, source_laws, core_laws, diagnostic_warnings, "
        "textbook_summary, phase2_campaign_contract, and synthesis_mode. "
        f"core_laws must contain at most {max_core_laws} laws. Each core law must include law_id, "
        "human_mechanics_name, mechanics_statement, tetris52_interpretation, standard_mechanics_terms, "
        "source_laws, corollaries, game_observable_signatures, failure_modes, falsification_tests, "
        "design_rules, and confidence. Use standard mechanics language such as crack deflection, "
        "crack bridging, residual ligament, stress redistribution, load-path continuity, process-zone "
        "shielding, crack-path tortuosity, instability, energy dissipation, off-path cracking, or "
        "boundary artifact. Keep off-path/high-score behavior as a diagnostic warning or unresolved "
        "hypothesis, not as a success law."
    )


def _laws_by_id(laws: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        str(item.get("law_id")): item
        for item in laws.get("abstract_laws", [])
        if isinstance(item, dict) and item.get("law_id")
    }


def build_template_core_textbook(
    laws: dict[str, Any],
    *,
    source_laws: str,
    max_core_laws: int = 4,
) -> dict[str, Any]:
    law_ids = list(_laws_by_id(laws))
    core = [
        {
            "law_id": "core_guided_crack_deflection_and_tortuosity",
            "human_mechanics_name": "Guided crack deflection and crack-path tortuosity",
            "mechanics_statement": (
                "Effective designs increase crack-path tortuosity through controlled on-path crack deflection "
                "rather than by fully blocking the crack or allowing bypass."
            ),
            "tetris52_interpretation": (
                "Use interior process zones, flanks, gates, or notches to shape the main crack corridor while "
                "keeping off_path_penalty low."
            ),
            "standard_mechanics_terms": ["crack deflection", "crack-path tortuosity", "process-zone shielding"],
            "source_laws": [
                item
                for item in [
                    "law_on_path_guided_interaction_beats_simple_blocking",
                    "law_total_crack_surface_is_helpful_but_non_sovereign",
                ]
                if item in law_ids
            ],
            "corollaries": [
                "Total crack surface is useful only when created through stable main-path interaction.",
                "A strong route can be clean without maximizing every score subterm.",
            ],
            "game_observable_signatures": [
                "main crack remains in intended corridor",
                "off_path_penalty near zero",
                "total_crack_surface and stable_crack_growth improve together",
            ],
            "failure_modes": ["full blockage", "barrier snap", "bypass around the process zone"],
            "falsification_tests": [
                "Compare guided-passage and fully blocked controls at matched area.",
                "Shift the interaction zone away from the crack corridor and test whether tortuosity/score drops.",
            ],
            "design_rules": [
                "Start from a clean on-path control.",
                "Perturb passage width or process-zone position before adding new mechanisms.",
            ],
            "confidence": "high",
        },
        {
            "law_id": "core_void_mediated_load_path_control",
            "human_mechanics_name": "Void-mediated load-path and process-zone control",
            "mechanics_statement": (
                "Deliberate empty-space features can control load-path continuity and process-zone shielding by "
                "preserving fracture passage while forcing interaction with surrounding material."
            ),
            "tetris52_interpretation": (
                "Channels, gates, and notches are active design variables, not missing material."
            ),
            "standard_mechanics_terms": ["load-path continuity", "process-zone shielding", "stress redistribution"],
            "source_laws": [
                item
                for item in [
                    "law_empty_space_can_be_a_primary_mechanics_feature",
                    "law_on_path_guided_interaction_beats_simple_blocking",
                ]
                if item in law_ids
            ],
            "corollaries": [
                "Filled controls are required before claiming a void is causal.",
                "A void can help by preventing overconstraint or by enabling two-sided engagement.",
            ],
            "game_observable_signatures": [
                "filled control loses cleanliness or score",
                "void-width sweep changes crack route",
                "edge and off-path metrics remain acceptable",
            ],
            "failure_modes": ["overwide notch loses interaction", "narrow gate overconstrains crack", "void enables bypass"],
            "falsification_tests": [
                "Fill the channel/gate/notch at matched area.",
                "Sweep void width and alignment while preserving surrounding material.",
            ],
            "design_rules": [
                "Assign each empty-space feature a physical role.",
                "Do not combine channel, gate, and notch without ablations.",
            ],
            "confidence": "moderate",
        },
        {
            "law_id": "core_realized_geometry_controls_stress_redistribution",
            "human_mechanics_name": "Realized geometry controls stress redistribution",
            "mechanics_statement": (
                "The realized position, interior distance, and crack-corridor overlap of a design can dominate "
                "nominal topology because they determine where stress redistribution and damage interaction occur."
            ),
            "tetris52_interpretation": (
                "The same Tetris family can change mechanism when shifted, clipped, or made edge-adjacent."
            ),
            "standard_mechanics_terms": ["stress redistribution", "boundary artifact", "instability"],
            "source_laws": [
                item
                for item in [
                    "law_interior_realization_is_often_as_important_as_topology",
                    "law_engagement_timing_along_the_crack_path_changes_tradeoffs",
                    "law_cluster_count_is_descriptive_not_causal",
                ]
                if item in law_ids
            ],
            "corollaries": [
                "Cluster count describes morphology but does not prove causality.",
                "Early, midspan, and terminal engagement must be compared with matched geometry controls.",
            ],
            "game_observable_signatures": [
                "small x/y shifts change score or failure mode",
                "edge_contact warnings correlate with poor or contaminated behavior",
                "corridor-overlap changes crack path",
            ],
            "failure_modes": ["edge artifact", "out-of-bounds repair changes mechanism", "terminal off-path load bearing"],
            "falsification_tests": [
                "Translate one feature across early/mid/late positions at matched area.",
                "Sweep edge distance while preserving topology and area.",
            ],
            "design_rules": [
                "Treat placement as a mechanics variable.",
                "Audit topology claims against realized geometry before accepting a law.",
            ],
            "confidence": "high",
        },
        {
            "law_id": "core_metric_signatures_are_diagnostics_not_mechanisms",
            "human_mechanics_name": "Metric signatures diagnose mechanisms but do not replace them",
            "mechanics_statement": (
                "Score terms such as crack surface, residual capacity, and cluster count are diagnostic signatures; "
                "they validate a mechanism only when consistent with crack path and load-history evidence."
            ),
            "tetris52_interpretation": (
                "High score, high residual, or high crack surface cannot be treated as proof without checking "
                "off-path cracking, secondary cracking, and stability."
            ),
            "standard_mechanics_terms": ["crack bridging", "residual ligament", "off-path cracking", "secondary cracking"],
            "source_laws": [
                item
                for item in [
                    "law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective",
                    "law_residual_capacity_is_not_a_primary_proxy_for_full_score",
                    "law_top_scores_near_termination_require_extra_artifact_screening",
                ]
                if item in law_ids
            ],
            "corollaries": [
                "Off-path high scores are hypothesis generators, not success laws.",
                "Residual capacity may indicate crack bridging or an unintended load path.",
            ],
            "game_observable_signatures": [
                "off_path_penalty, daughter_crack_score, and secondary cells are checked before accepting residual gains",
                "load-bearing off-path partial cases stay in the audit bucket",
                "full score is interpreted with crack maps and load histories",
            ],
            "failure_modes": ["reward hacking by off-path fracture", "residual artifact", "surface-only overoptimization"],
            "falsification_tests": [
                "Remove suspected alternate load paths and test whether residual gain survives.",
                "Compare equal-score variants with different crack paths and load histories.",
            ],
            "design_rules": [
                "Never promote a scalar metric to a mechanics mechanism alone.",
                "Separate design improvement from mechanism validation in every Phase-2 campaign.",
            ],
            "confidence": "high",
        },
    ]
    return {
        **artifact_header(
            protocol=CORE_MECHANICS_TEXTBOOK_PROTOCOL,
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        ),
        "source_laws": source_laws,
        "source_abstract_laws": [
            {"law_id": item.get("law_id"), "confidence": item.get("confidence")}
            for item in laws.get("abstract_laws", [])
            if isinstance(item, dict)
        ],
        "max_core_laws": max_core_laws,
        "core_laws": core[:max_core_laws],
        "diagnostic_warnings": [
            {
                "warning_id": "off_path_high_score_is_not_validation",
                "warning": (
                    "Off-path or daughter-crack high scores must generate cleanup and ablation tests; they do not "
                    "validate a success law until the clean mechanism survives."
                ),
                "related_terms": ["off-path cracking", "secondary cracking", "residual ligament"],
            }
        ],
        "textbook_summary": [
            "Use mechanics laws as compact hypotheses, not as final truth.",
            "A valid law must connect geometry, stress/load redistribution, crack evolution, and measurable game signatures.",
            "Every Phase-2 design campaign should test at least one law and one possible failure mode.",
        ],
        "phase2_campaign_contract": [
            "Name the core law being applied.",
            "Name the observable FEM signatures expected if the law is right.",
            "Include one control and one ablation or perturbation.",
            "Treat off-path high score as a diagnostic warning, not validation.",
        ],
        "synthesis_mode": "template",
    }


def _openai_core_textbook(
    *,
    model: str,
    laws: dict[str, Any],
    source_laws: str,
    max_core_laws: int,
) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is required for --agent openai")
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("openai package is required for --agent openai") from exc
    payload = {
        "task": "Compress Phase-2 mechanics laws into a small human-auditable mechanics textbook.",
        "purpose": (
            "The previous laws are useful but too numerous. Create a compact set of core laws in standard "
            "fracture/mechanics language while preserving Tetris-52 observable signatures."
        ),
        "schema_instruction": _core_textbook_schema_prompt(max_core_laws),
        "standard_mechanics_terms": sorted(STANDARD_MECHANICS_TERMS),
        "source_laws": source_laws,
        "mechanics_laws": laws,
        "requirements": [
            f"Use at most {max_core_laws} core laws.",
            "Each law must use standard mechanics language and also define Tetris-52 observable signatures.",
            "Do not delete the existing detailed laws; compress them into higher-level laws with corollaries.",
            "Off-path/high-score behavior must be a diagnostic warning or unresolved hypothesis, not a success law.",
            "Every law must include falsification tests suitable for later FEM campaigns.",
        ],
    }
    system = (
        "You are writing a compact fracture mechanics textbook for an LLM game agent. "
        "Compress experience into a few auditable mechanics laws. Be scientifically conservative."
    )
    response = OpenAI(api_key=api_key).responses.create(
        model=model,
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(payload, indent=2, sort_keys=True)},
        ],
    )
    text = getattr(response, "output_text", None)
    if not text:
        raise RuntimeError("OpenAI response did not include output_text")
    data = json.loads(text)
    data.setdefault("synthesis_mode", "openai")
    return data


def normalize_core_textbook_schema(data: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(data)
    laws = normalized.get("core_laws")
    if not isinstance(laws, list):
        return normalized
    repairs: list[dict[str, Any]] = []
    normalized_laws: list[Any] = []
    for index, law in enumerate(laws):
        if not isinstance(law, dict):
            normalized_laws.append(law)
            continue
        item = dict(law)
        confidence = _normalize_confidence(item.get("confidence"))
        if confidence and confidence != item.get("confidence"):
            repairs.append(
                {
                    "path": f"core_laws[{index}].confidence",
                    "original": item.get("confidence"),
                    "normalized": confidence,
                }
            )
            item["confidence"] = confidence
        normalized_laws.append(item)
    normalized["core_laws"] = normalized_laws
    if repairs:
        normalized["schema_normalizations"] = list(normalized.get("schema_normalizations", [])) + repairs
    return normalized


def validate_core_textbook(data: dict[str, Any], *, max_core_laws: int = 4) -> list[str]:
    errors: list[str] = []
    if data.get("protocol") != CORE_MECHANICS_TEXTBOOK_PROTOCOL:
        errors.append("protocol must be tetris52_phase2_core_mechanics_textbook_v1")
    if data.get("artifact_role") != ARTIFACT_AGENT_MEMORY or data.get("audience") != "agent":
        errors.append("core textbook must be agent_memory for audience agent")
    if data.get("can_feed_agent") is not True:
        errors.append("core textbook must have can_feed_agent=true")
    laws = data.get("core_laws")
    if not isinstance(laws, list) or not laws:
        errors.append("core_laws must be a nonempty list")
        return errors
    if len(laws) > max_core_laws:
        errors.append(f"core_laws must have at most {max_core_laws} laws, got {len(laws)}")
    for index, law in enumerate(laws):
        if not isinstance(law, dict):
            errors.append(f"core_laws[{index}] must be an object")
            continue
        if law.get("confidence") not in ALLOWED_CONFIDENCE:
            errors.append(f"core_laws[{index}].confidence is invalid: {law.get('confidence')}")
        for field in [
            "law_id",
            "human_mechanics_name",
            "mechanics_statement",
            "tetris52_interpretation",
            "standard_mechanics_terms",
            "source_laws",
            "corollaries",
            "game_observable_signatures",
            "failure_modes",
            "falsification_tests",
            "design_rules",
        ]:
            if field not in law:
                errors.append(f"core_laws[{index}].{field} is required")
        terms = law.get("standard_mechanics_terms")
        if not isinstance(terms, list) or not terms:
            errors.append(f"core_laws[{index}].standard_mechanics_terms must be a nonempty list")
        elif not any(str(term).lower() in STANDARD_MECHANICS_TERMS for term in terms):
            errors.append(f"core_laws[{index}].standard_mechanics_terms must include a recognized mechanics term")
    warnings = data.get("diagnostic_warnings", [])
    warning_text = json.dumps(warnings).lower() if isinstance(warnings, list) else ""
    if "off-path" not in warning_text and "off_path" not in warning_text:
        errors.append("diagnostic_warnings must include off-path/high-score caution")
    return errors


def render_core_textbook_markdown(data: dict[str, Any]) -> str:
    def append_nested(lines: list[str], value: Any, *, indent: str = "- ") -> None:
        if isinstance(value, list):
            for item in value:
                append_nested(lines, item, indent=indent)
        elif isinstance(value, dict):
            label = value.get("rule_id") or value.get("warning_id") or value.get("id")
            statement = (
                value.get("statement")
                or value.get("warning")
                or value.get("rule")
                or value.get("text")
                or value.get("description")
            )
            if label and statement:
                lines.append(f"{indent}`{label}`: {statement}")
                for key in ["status", "diagnostic_signatures", "required_followup", "applies_to"]:
                    nested = value.get(key)
                    if nested:
                        if isinstance(nested, list):
                            lines.append(f"  - {key}: " + "; ".join(str(item) for item in nested))
                        else:
                            lines.append(f"  - {key}: {nested}")
                return
            for key, nested in value.items():
                lines.append(f"{indent}{key}:")
                append_nested(lines, nested, indent="  - ")
        else:
            lines.append(f"{indent}{value}")

    lines = [
        "# Core Fracture Game Mechanics Textbook",
        "",
        "This is compact agent-facing mechanics memory. It compresses Phase-1 observations and Phase-2 law notes into a small set of auditable mechanics laws.",
        "",
        f"- protocol: `{data.get('protocol')}`",
        f"- source laws: `{data.get('source_laws')}`",
        f"- synthesis mode: `{data.get('synthesis_mode', 'unknown')}`",
        f"- max core laws: `{data.get('max_core_laws')}`",
        "",
        "## Core Laws",
        "",
    ]
    for law in data.get("core_laws", []):
        lines += [
            f"### `{law.get('law_id')}`",
            "",
            f"- mechanics name: {law.get('human_mechanics_name')}",
            f"- confidence: `{law.get('confidence')}`",
            f"- mechanics statement: {law.get('mechanics_statement')}",
            f"- Tetris-52 interpretation: {law.get('tetris52_interpretation')}",
            f"- standard terms: `{', '.join(str(item) for item in law.get('standard_mechanics_terms', []))}`",
            f"- source laws: `{', '.join(str(item) for item in law.get('source_laws', []))}`",
            "",
            "Corollaries:",
        ]
        for item in law.get("corollaries", []):
            lines.append(f"- {item}")
        lines.append("")
        lines.append("Game-observable signatures:")
        for item in law.get("game_observable_signatures", []):
            lines.append(f"- {item}")
        lines.append("")
        lines.append("Failure modes:")
        for item in law.get("failure_modes", []):
            lines.append(f"- {item}")
        lines.append("")
        lines.append("Falsification tests:")
        for item in law.get("falsification_tests", []):
            lines.append(f"- {item}")
        lines.append("")
        lines.append("Design rules:")
        for item in law.get("design_rules", []):
            lines.append(f"- {item}")
        lines.append("")
    lines += ["## Diagnostic Warnings", ""]
    append_nested(lines, data.get("diagnostic_warnings", []))
    lines += ["", "## Textbook Summary", ""]
    append_nested(lines, data.get("textbook_summary", []))
    lines += ["", "## Phase-2 Campaign Contract", ""]
    append_nested(lines, data.get("phase2_campaign_contract", []))
    return "\n".join(lines).rstrip() + "\n"


def render_core_textbook_audit(data: dict[str, Any], errors: list[str], *, max_core_laws: int = 4) -> str:
    laws = data.get("core_laws", [])
    law_count = len(laws) if isinstance(laws, list) else 0
    has_terms = all(bool(item.get("standard_mechanics_terms")) for item in laws if isinstance(item, dict))
    has_signatures = all(bool(item.get("game_observable_signatures")) for item in laws if isinstance(item, dict))
    has_falsification = all(bool(item.get("falsification_tests")) for item in laws if isinstance(item, dict))
    warning_text = json.dumps(data.get("diagnostic_warnings", [])).lower()
    lines = [
        "# Core Mechanics Textbook Audit",
        "",
        "This is a human-facing audit. It must not be loaded into agent prompts automatically.",
        "",
        "```json",
        json.dumps(
            {
                "protocol": CORE_TEXTBOOK_AUDIT_PROTOCOL,
                "artifact_role": ARTIFACT_HUMAN_AUDIT,
                "audience": "human",
                "can_feed_agent": False,
            },
            indent=2,
            sort_keys=True,
        ),
        "```",
        "",
        "## Checks",
        "",
        f"- compact law count <= {max_core_laws}: `{law_count <= max_core_laws}`",
        f"- every law has standard mechanics terms: `{has_terms}`",
        f"- every law has game-observable signatures: `{has_signatures}`",
        f"- every law has falsification tests: `{has_falsification}`",
        f"- off-path/high-score warning present: `{'off-path' in warning_text or 'off_path' in warning_text}`",
        "",
        "## Validation Errors",
        "",
    ]
    if errors:
        lines += [f"- {error}" for error in errors]
    else:
        lines.append("- none")
    lines += ["", "## Core Laws", ""]
    if isinstance(laws, list):
        for item in laws:
            if isinstance(item, dict):
                lines.append(f"- `{item.get('law_id')}`: {item.get('human_mechanics_name')} / `{item.get('confidence')}`")
    return "\n".join(lines).rstrip() + "\n"


def build_core_textbook_outputs(
    *,
    mechanics_laws_path: Path,
    output_dir: Path,
    agent: str = "template",
    model: str = "gpt-5.4",
    max_core_laws: int = 4,
) -> dict[str, Any]:
    laws = normalize_mechanics_laws_schema(read_json(mechanics_laws_path))
    law_errors = validate_mechanics_laws(laws)
    if law_errors:
        raise ValueError("source mechanics laws failed validation:\n  - " + "\n  - ".join(law_errors))
    if agent == "template":
        textbook = build_template_core_textbook(laws, source_laws=str(mechanics_laws_path), max_core_laws=max_core_laws)
    elif agent == "openai":
        textbook = _openai_core_textbook(
            model=model,
            laws=laws,
            source_laws=str(mechanics_laws_path),
            max_core_laws=max_core_laws,
        )
    else:
        raise ValueError(f"unsupported core textbook agent: {agent}")
    textbook["max_core_laws"] = max_core_laws
    textbook = normalize_core_textbook_schema(textbook)
    errors = validate_core_textbook(textbook, max_core_laws=max_core_laws)
    if errors:
        raise ValueError("Phase-2 core mechanics textbook failed validation:\n  - " + "\n  - ".join(errors))
    output_dir.mkdir(parents=True, exist_ok=True)
    textbook_path = output_dir / "core_mechanics_textbook.json"
    textbook_md_path = output_dir / "CORE_FRACTURE_GAME_TEXTBOOK.md"
    audit_path = output_dir / "CORE_MECHANICS_TEXTBOOK_AUDIT.md"
    write_json(textbook_path, textbook)
    textbook_md_path.write_text(render_core_textbook_markdown(textbook), encoding="utf-8")
    audit_path.write_text(render_core_textbook_audit(textbook, errors, max_core_laws=max_core_laws), encoding="utf-8")
    return {
        "core_textbook": str(textbook_path),
        "core_textbook_md": str(textbook_md_path),
        "audit": str(audit_path),
    }
