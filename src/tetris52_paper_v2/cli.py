"""CLI helpers for the Tetris-52 paper v2 workflow."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .agent_memory import mark_agent_memory
from .campaign_summary import build_cycle_summary
from .contracts import normalize_system_goal
from .geometry_gate import write_geometry_gate
from .human_audit import write_campaign_audit, write_campaign_audit_suite, write_process_trace
from .phase2_design import (
    build_cycle_contract_outputs,
    update_global_phase2_memory,
    validate_shared_task,
    write_campaign_card,
    write_cycle_decision,
    write_cycle_update,
    write_shared_task,
)
from .phase2_design_audit import write_phase2_design_audit
from .phase2_mechanics import build_core_textbook_outputs, build_phase2_laws_outputs, build_phase2_mechanics_outputs
from .run_state import read_json, upsert_campaign, write_initial_run_state, write_json


def _load_json_if_exists(path: Path) -> dict[str, Any] | None:
    return read_json(path) if path.exists() else None


def _split_paths(text: str | None) -> list[Path]:
    if not text or text == "none":
        return []
    return [Path(item).expanduser() for item in text.split(",") if item.strip() and item.strip() != "none"]


def _cmd_goal_json(args: argparse.Namespace) -> int:
    print(json.dumps(normalize_system_goal(args.goal).to_dict(), indent=2, sort_keys=True))
    return 0


def _cmd_init_run_state(args: argparse.Namespace) -> int:
    state = write_initial_run_state(
        Path(args.output),
        run_id=args.run_id,
        knowledge_condition=args.knowledge_condition,
        system_goal=args.system_goal,
        max_campaigns=args.max_campaigns,
        max_cycles_per_campaign=args.max_cycles_per_campaign,
        batch_size=args.batch_size,
        max_batches=args.max_batches,
    )
    print(f"wrote {args.output}")
    print(f"system_goal={state['system_goal']['goal_id']}")
    return 0


def _cmd_mark_memory(args: argparse.Namespace) -> int:
    memory = read_json(Path(args.input))
    marked = mark_agent_memory(memory, system_goal=args.system_goal)
    write_json(Path(args.output), marked)
    print(f"wrote {args.output}")
    return 0


def _cmd_cycle_summary(args: argparse.Namespace) -> int:
    compiled = _load_json_if_exists(Path(args.compiled)) if args.compiled else None
    geometry_feedback = _load_json_if_exists(Path(args.geometry_feedback)) if args.geometry_feedback else None
    feedbacks = [read_json(path) for path in _split_paths(args.feedback)]
    selections = [read_json(path) for path in _split_paths(args.selection)]
    previous = _load_json_if_exists(Path(args.previous_cycle_summary)) if args.previous_cycle_summary else None
    summary = build_cycle_summary(
        campaign_id=args.campaign_id,
        cycle_id=args.cycle_id,
        system_goal=args.system_goal,
        compiled=compiled,
        feedbacks=feedbacks,
        selections=selections,
        geometry_feedback=geometry_feedback,
        previous_cycle_summary=previous,
        stop_reason=args.stop_reason,
    )
    write_json(Path(args.output), summary)
    print(f"wrote {args.output}")
    print(f"best_design_id={summary.get('best_design_id')}")
    return 0


def _cmd_geometry_gate(args: argparse.Namespace) -> int:
    gate = write_geometry_gate(
        Path(args.output),
        round_dir=Path(args.round_dir),
        min_valid_variants=args.min_valid_variants,
        allow_contract_fail_fem=bool(args.allow_contract_fail_fem),
    )
    print(f"wrote {args.output}")
    print(f"geometry_gate_status={gate['status']}")
    print(f"should_run_fem={str(gate['should_run_fem']).lower()}")
    print(f"valid_variants={gate['valid_variant_count']}")
    print(f"required_min_valid_variants={gate['min_valid_variants']}")
    if gate.get("reasons"):
        print("reasons=" + "; ".join(str(item) for item in gate["reasons"]))
    return 0


def _cmd_upsert_campaign(args: argparse.Namespace) -> int:
    state = read_json(Path(args.run_state))
    campaign = read_json(Path(args.campaign_state))
    upsert_campaign(state, campaign)
    write_json(Path(args.run_state), state)
    print(f"updated {args.run_state}")
    return 0


def _cmd_process_trace(args: argparse.Namespace) -> int:
    state = read_json(Path(args.run_state))
    summaries = [read_json(path) for path in _split_paths(args.cycle_summaries)]
    write_process_trace(Path(args.output), run_state=state, campaign_summaries=summaries)
    print(f"wrote {args.output}")
    return 0


def _cmd_campaign_audit(args: argparse.Namespace) -> int:
    output = Path(args.output)
    json_output = Path(args.json_output) if args.json_output else output.with_suffix(".json")
    audit = write_campaign_audit(
        output,
        run_root=Path(args.run_root),
        campaign_id=args.campaign_id,
        json_output=json_output,
        max_representatives=args.max_representatives,
    )
    print(f"wrote {output}")
    print(f"wrote {json_output}")
    print(f"artifact_role={audit.get('artifact_role')}")
    print(f"can_feed_agent={str(audit.get('can_feed_agent')).lower()}")
    print(f"cycles={audit.get('raw_evidence_counts', {}).get('cycles')}")
    print(f"evaluated_designs={audit.get('raw_evidence_counts', {}).get('evaluated_designs')}")
    return 0


def _cmd_campaign_audit_suite(args: argparse.Namespace) -> int:
    audit = write_campaign_audit_suite(
        Path(args.output_dir),
        run_root=Path(args.run_root),
        campaign_id=args.campaign_id,
        max_representatives=args.max_representatives,
    )
    outputs = audit.get("audit_suite_outputs", {})
    print(f"wrote {outputs.get('campaign_audit')}")
    print(f"wrote {outputs.get('campaign_audit_json')}")
    print(f"wrote {outputs.get('learning_process_interpretation')}")
    print(f"wrote {outputs.get('agent_honesty_audit')}")
    print(f"artifact_role={audit.get('artifact_role')}")
    print(f"can_feed_agent={str(audit.get('can_feed_agent')).lower()}")
    print(f"cycles={audit.get('raw_evidence_counts', {}).get('cycles')}")
    print(f"evaluated_designs={audit.get('raw_evidence_counts', {}).get('evaluated_designs')}")
    return 0


def _cmd_build_mechanism_understanding(args: argparse.Namespace) -> int:
    campaign_ids = [item.strip() for item in args.campaign_ids.split(",") if item.strip()]
    outputs = build_phase2_mechanics_outputs(
        run_root=Path(args.run_root),
        campaign_ids=campaign_ids,
        output_dir=Path(args.output_dir),
        agent=args.agent,
        model=args.model,
        allow_missing=bool(args.allow_missing),
    )
    print(f"wrote {outputs['mechanism_understanding']}")
    print(f"wrote {outputs['mechanism_understanding_md']}")
    print(f"wrote {outputs['master_state']}")
    print(f"wrote {outputs['audit']}")
    return 0


def _cmd_build_mechanics_laws(args: argparse.Namespace) -> int:
    outputs = build_phase2_laws_outputs(
        mechanism_understanding_path=Path(args.mechanism_understanding),
        output_dir=Path(args.output_dir),
        agent=args.agent,
        model=args.model,
    )
    print(f"wrote {outputs['mechanics_laws']}")
    print(f"wrote {outputs['mechanics_laws_md']}")
    print(f"wrote {outputs['textbook']}")
    print(f"wrote {outputs['audit']}")
    return 0


def _cmd_build_core_textbook(args: argparse.Namespace) -> int:
    outputs = build_core_textbook_outputs(
        mechanics_laws_path=Path(args.mechanics_laws),
        output_dir=Path(args.output_dir),
        agent=args.agent,
        model=args.model,
        max_core_laws=args.max_core_laws,
    )
    print(f"wrote {outputs['core_textbook']}")
    print(f"wrote {outputs['core_textbook_md']}")
    print(f"wrote {outputs['audit']}")
    return 0


def _cmd_init_phase2_shared_task(args: argparse.Namespace) -> int:
    task = write_shared_task(
        Path(args.output),
        run_id=args.run_id,
        knowledge_condition=args.knowledge_condition,
        system_goal=args.system_goal,
        core_textbook_path=Path(args.core_textbook),
        task_id=args.task_id,
        task_text=args.task_text,
    )
    errors = validate_shared_task(task)
    if errors:
        raise ValueError("Phase-2 shared task failed validation:\n  - " + "\n  - ".join(errors))
    print(f"wrote {args.output}")
    print(f"task_id={task.get('task_id')}")
    print(f"can_feed_agent={str(task.get('can_feed_agent')).lower()}")
    return 0


def _cmd_build_phase2_cycle_contract(args: argparse.Namespace) -> int:
    outputs = build_cycle_contract_outputs(
        shared_task_path=Path(args.shared_task),
        core_textbook_path=Path(args.core_textbook),
        campaign_id=args.campaign_id,
        cycle_id=args.cycle_id,
        output_dir=Path(args.output_dir),
        agent=args.agent,
        model=args.model,
        backend_campaign_memory_path=Path(args.backend_campaign_memory)
        if args.backend_campaign_memory and args.backend_campaign_memory != "none"
        else None,
        previous_cycle_update_path=Path(args.previous_cycle_update)
        if args.previous_cycle_update and args.previous_cycle_update != "none"
        else None,
        previous_cycle_decision_path=Path(args.previous_cycle_decision)
        if args.previous_cycle_decision and args.previous_cycle_decision != "none"
        else None,
        plan_repair_attempts=args.plan_repair_attempts,
    )
    print(f"wrote {outputs['law_application_plan']}")
    print(f"wrote {outputs['cycle_contract']}")
    print(f"wrote {outputs['pressure_gate']}")
    print(f"wrote {outputs['phase2_agent_memory']}")
    print(f"wrote {outputs['campaign_directive']}")
    return 0


def _cmd_update_phase2_cycle_learning(args: argparse.Namespace) -> int:
    feedback_paths = _split_paths(args.feedback)
    update = write_cycle_update(
        output=Path(args.output),
        campaign_id=args.campaign_id,
        cycle_id=args.cycle_id,
        law_plan_path=Path(args.law_application_plan),
        cycle_contract_path=Path(args.cycle_contract),
        cycle_summary_path=Path(args.cycle_summary),
        feedback_paths=feedback_paths,
        system_goal=args.system_goal,
        previous_cycle_update_path=Path(args.previous_cycle_update)
        if args.previous_cycle_update and args.previous_cycle_update != "none"
        else None,
    )
    print(f"wrote {args.output}")
    print(f"performance_status={update.get('performance_status')}")
    print(f"best_design={update.get('best_design', {}).get('design_id')}")
    print(f"raw_best_design={update.get('raw_best_design', {}).get('design_id')}")
    return 0


def _cmd_build_phase2_cycle_decision(args: argparse.Namespace) -> int:
    previous_decisions = _split_paths(args.previous_cycle_decisions)
    decision = write_cycle_decision(
        output=Path(args.output),
        cycle_update_path=Path(args.cycle_update),
        previous_cycle_decision_paths=previous_decisions,
    )
    print(f"wrote {args.output}")
    print(f"evidence_state={decision.get('evidence_state')}")
    print(f"next_pressure={decision.get('next_pressure')}")
    return 0


def _cmd_build_phase2_campaign_card(args: argparse.Namespace) -> int:
    card = write_campaign_card(
        output=Path(args.output),
        campaign_id=args.campaign_id,
        shared_task_path=Path(args.shared_task),
        campaign_dir=Path(args.campaign_dir),
        system_goal=args.system_goal,
    )
    print(f"wrote {args.output}")
    print(f"best_design={card.get('best_design', {}).get('design_id')}")
    if args.global_memory:
        memory = update_global_phase2_memory(
            memory_path=Path(args.global_memory),
            campaign_card=card,
            shared_task_path=Path(args.shared_task),
        )
        print(f"updated {args.global_memory}")
        print(f"condition_champion={memory.get('condition_champion', {}).get('design_id')}")
    return 0


def _cmd_phase2_design_audit(args: argparse.Namespace) -> int:
    output = Path(args.output)
    json_output = Path(args.json_output) if args.json_output else output.with_suffix(".json")
    audit = write_phase2_design_audit(
        campaign_dir=Path(args.campaign_dir),
        output=output,
        json_output=json_output,
    )
    print(f"wrote {output}")
    print(f"wrote {json_output}")
    print(f"artifact_role={audit.get('artifact_role')}")
    print(f"can_feed_agent={str(audit.get('can_feed_agent')).lower()}")
    print(f"cycles={audit.get('cycle_count')}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    goal = sub.add_parser("goal-json")
    goal.add_argument("--goal", default="full_score")
    goal.set_defaults(func=_cmd_goal_json)

    init = sub.add_parser("init-run-state")
    init.add_argument("--output", required=True)
    init.add_argument("--run-id", required=True)
    init.add_argument("--knowledge-condition", required=True)
    init.add_argument("--system-goal", default="full_score")
    init.add_argument("--max-campaigns", type=int, default=3)
    init.add_argument("--max-cycles-per-campaign", type=int, default=3)
    init.add_argument("--batch-size", type=int, default=5)
    init.add_argument("--max-batches", type=int, default=3)
    init.set_defaults(func=_cmd_init_run_state)

    mark = sub.add_parser("mark-agent-memory")
    mark.add_argument("--input", required=True)
    mark.add_argument("--output", required=True)
    mark.add_argument("--system-goal", default="full_score")
    mark.set_defaults(func=_cmd_mark_memory)

    cycle = sub.add_parser("cycle-summary")
    cycle.add_argument("--campaign-id", required=True)
    cycle.add_argument("--cycle-id", required=True)
    cycle.add_argument("--system-goal", default="full_score")
    cycle.add_argument("--compiled", default="")
    cycle.add_argument("--geometry-feedback", default="")
    cycle.add_argument("--feedback", default="none")
    cycle.add_argument("--selection", default="none")
    cycle.add_argument("--previous-cycle-summary", default="")
    cycle.add_argument("--stop-reason", default="")
    cycle.add_argument("--output", required=True)
    cycle.set_defaults(func=_cmd_cycle_summary)

    gate = sub.add_parser("geometry-gate")
    gate.add_argument("--round-dir", required=True)
    gate.add_argument("--min-valid-variants", type=int, required=True)
    gate.add_argument("--allow-contract-fail-fem", action="store_true")
    gate.add_argument("--output", required=True)
    gate.set_defaults(func=_cmd_geometry_gate)

    upsert = sub.add_parser("upsert-campaign")
    upsert.add_argument("--run-state", required=True)
    upsert.add_argument("--campaign-state", required=True)
    upsert.set_defaults(func=_cmd_upsert_campaign)

    trace = sub.add_parser("process-trace")
    trace.add_argument("--run-state", required=True)
    trace.add_argument("--cycle-summaries", default="none")
    trace.add_argument("--output", required=True)
    trace.set_defaults(func=_cmd_process_trace)

    audit = sub.add_parser("campaign-audit")
    audit.add_argument("--run-root", required=True)
    audit.add_argument("--campaign-id", required=True)
    audit.add_argument("--output", required=True)
    audit.add_argument("--json-output", default="")
    audit.add_argument("--max-representatives", type=int, default=6)
    audit.set_defaults(func=_cmd_campaign_audit)

    audit_suite = sub.add_parser("campaign-audit-suite")
    audit_suite.add_argument("--run-root", required=True)
    audit_suite.add_argument("--campaign-id", required=True)
    audit_suite.add_argument("--output-dir", required=True)
    audit_suite.add_argument("--max-representatives", type=int, default=6)
    audit_suite.set_defaults(func=_cmd_campaign_audit_suite)

    phase2 = sub.add_parser("build-mechanism-understanding")
    phase2.add_argument("--run-root", required=True)
    phase2.add_argument("--campaign-ids", required=True)
    phase2.add_argument("--output-dir", required=True)
    phase2.add_argument("--agent", choices=["template", "openai"], default="template")
    phase2.add_argument("--model", default="gpt-5.4")
    phase2.add_argument("--allow-missing", action="store_true")
    phase2.set_defaults(func=_cmd_build_mechanism_understanding)

    laws = sub.add_parser("build-mechanics-laws")
    laws.add_argument("--mechanism-understanding", required=True)
    laws.add_argument("--output-dir", required=True)
    laws.add_argument("--agent", choices=["template", "openai"], default="template")
    laws.add_argument("--model", default="gpt-5.4")
    laws.set_defaults(func=_cmd_build_mechanics_laws)

    core = sub.add_parser("build-core-textbook")
    core.add_argument("--mechanics-laws", required=True)
    core.add_argument("--output-dir", required=True)
    core.add_argument("--agent", choices=["template", "openai"], default="template")
    core.add_argument("--model", default="gpt-5.4")
    core.add_argument("--max-core-laws", type=int, default=4)
    core.set_defaults(func=_cmd_build_core_textbook)

    phase2_task = sub.add_parser("init-phase2-shared-task")
    phase2_task.add_argument("--output", required=True)
    phase2_task.add_argument("--run-id", required=True)
    phase2_task.add_argument("--knowledge-condition", required=True)
    phase2_task.add_argument("--system-goal", default="full_score")
    phase2_task.add_argument("--core-textbook", required=True)
    phase2_task.add_argument("--task-id", default="phase2_reliable_high_score")
    phase2_task.add_argument(
        "--task-text",
        default=(
            "Use everything learned from the fracture game to produce a reliable, high-scoring "
            "Tetris-52 design. Select, combine, revise, or reject learned laws as needed, but "
            "base every design move on expected FEM evidence and avoid false success from artifacts."
        ),
    )
    phase2_task.set_defaults(func=_cmd_init_phase2_shared_task)

    phase2_contract = sub.add_parser("build-phase2-cycle-contract")
    phase2_contract.add_argument("--shared-task", required=True)
    phase2_contract.add_argument("--core-textbook", required=True)
    phase2_contract.add_argument("--campaign-id", required=True)
    phase2_contract.add_argument("--cycle-id", required=True)
    phase2_contract.add_argument("--output-dir", required=True)
    phase2_contract.add_argument("--agent", choices=["template", "openai"], default="template")
    phase2_contract.add_argument("--model", default="gpt-5.4")
    phase2_contract.add_argument("--backend-campaign-memory", default="none")
    phase2_contract.add_argument("--previous-cycle-update", default="none")
    phase2_contract.add_argument("--previous-cycle-decision", default="none")
    phase2_contract.add_argument("--plan-repair-attempts", type=int, default=1)
    phase2_contract.set_defaults(func=_cmd_build_phase2_cycle_contract)

    phase2_update = sub.add_parser("update-phase2-cycle-learning")
    phase2_update.add_argument("--campaign-id", required=True)
    phase2_update.add_argument("--cycle-id", required=True)
    phase2_update.add_argument("--system-goal", default="full_score")
    phase2_update.add_argument("--law-application-plan", required=True)
    phase2_update.add_argument("--cycle-contract", required=True)
    phase2_update.add_argument("--cycle-summary", required=True)
    phase2_update.add_argument("--feedback", default="none")
    phase2_update.add_argument("--previous-cycle-update", default="none")
    phase2_update.add_argument("--output", required=True)
    phase2_update.set_defaults(func=_cmd_update_phase2_cycle_learning)

    phase2_decision = sub.add_parser("build-phase2-cycle-decision")
    phase2_decision.add_argument("--cycle-update", required=True)
    phase2_decision.add_argument("--previous-cycle-decisions", default="none")
    phase2_decision.add_argument("--output", required=True)
    phase2_decision.set_defaults(func=_cmd_build_phase2_cycle_decision)

    phase2_card = sub.add_parser("build-phase2-campaign-card")
    phase2_card.add_argument("--campaign-id", required=True)
    phase2_card.add_argument("--shared-task", required=True)
    phase2_card.add_argument("--campaign-dir", required=True)
    phase2_card.add_argument("--system-goal", default="full_score")
    phase2_card.add_argument("--output", required=True)
    phase2_card.add_argument("--global-memory", default="")
    phase2_card.set_defaults(func=_cmd_build_phase2_campaign_card)

    phase2_audit = sub.add_parser("phase2-design-audit")
    phase2_audit.add_argument("--campaign-dir", required=True)
    phase2_audit.add_argument("--output", required=True)
    phase2_audit.add_argument("--json-output", default="")
    phase2_audit.set_defaults(func=_cmd_phase2_design_audit)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
