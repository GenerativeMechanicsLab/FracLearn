"""Agent-memory helpers for Tetris-52 paper v2."""

from __future__ import annotations

from typing import Any

from .contracts import ARTIFACT_AGENT_MEMORY, PROTOCOL_PREFIX, artifact_header, assert_agent_safe_artifact, normalize_system_goal


def mark_agent_memory(memory: dict[str, Any], *, system_goal: str | dict[str, Any]) -> dict[str, Any]:
    """Return a v2-labeled campaign memory without changing its existing content."""
    goal = normalize_system_goal(system_goal)
    wrapped = dict(memory)
    wrapped.update(
        artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_agent_memory_wrapper_v1",
            artifact_role=ARTIFACT_AGENT_MEMORY,
            audience="agent",
            can_feed_agent=True,
        )
    )
    wrapped["system_goal"] = goal.to_dict()
    wrapped["backend_protocol"] = memory.get("protocol")
    return wrapped


def ensure_no_human_audit_in_agent_memory(*artifacts: dict[str, Any]) -> None:
    for artifact in artifacts:
        assert_agent_safe_artifact(artifact)
