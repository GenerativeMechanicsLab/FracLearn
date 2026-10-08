"""Run-state helpers for automatic Tetris-52 paper v2 campaigns."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .contracts import ARTIFACT_RUN_STATE, PROTOCOL_PREFIX, artifact_header, normalize_system_goal


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def initial_run_state(
    *,
    run_id: str,
    knowledge_condition: str,
    system_goal: str | dict[str, Any] | None,
    max_campaigns: int,
    max_cycles_per_campaign: int,
    batch_size: int,
    max_batches: int,
) -> dict[str, Any]:
    goal = normalize_system_goal(system_goal)
    return {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_run_state_v1",
            artifact_role=ARTIFACT_RUN_STATE,
            audience="runner",
            can_feed_agent=True,
        ),
        "run_id": run_id,
        "knowledge_condition": knowledge_condition,
        "system_goal": goal.to_dict(),
        "created_at_utc": utc_now(),
        "updated_at_utc": utc_now(),
        "limits": {
            "max_campaigns": int(max_campaigns),
            "max_cycles_per_campaign": int(max_cycles_per_campaign),
            "batch_size": int(batch_size),
            "max_batches": int(max_batches),
        },
        "status": "initialized",
        "campaigns": [],
        "current_campaign": None,
        "stop_reasons": [],
    }


def write_json(path: Path, data: dict[str, Any]) -> None:
    import json

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_json(path: Path) -> dict[str, Any]:
    import json

    return json.loads(path.read_text(encoding="utf-8"))


def write_initial_run_state(path: Path, **kwargs: Any) -> dict[str, Any]:
    state = initial_run_state(**kwargs)
    write_json(path, state)
    return state


def upsert_campaign(state: dict[str, Any], campaign_record: dict[str, Any]) -> dict[str, Any]:
    campaign_id = campaign_record["campaign_id"]
    campaigns = [row for row in state.get("campaigns", []) if row.get("campaign_id") != campaign_id]
    campaigns.append(campaign_record)
    state["campaigns"] = campaigns
    state["current_campaign"] = campaign_id
    state["updated_at_utc"] = utc_now()
    state["status"] = "running"
    return state
