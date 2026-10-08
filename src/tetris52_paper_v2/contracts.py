"""Shared contracts for the Tetris-52 paper v2 workflow."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any


PROTOCOL_PREFIX = "tetris52_paper_v2"

ARTIFACT_RUN_STATE = "run_state"
ARTIFACT_AGENT_MEMORY = "agent_memory"
ARTIFACT_MEASURED_EVIDENCE = "measured_evidence"
ARTIFACT_CAMPAIGN_SUMMARY = "campaign_summary"
ARTIFACT_HUMAN_AUDIT = "human_audit"


@dataclass(frozen=True)
class SystemGoal:
    goal_id: str
    primary_metric: str
    secondary_metrics: tuple[str, ...]
    avoid_metrics: tuple[str, ...]
    goal_text: str
    maximize: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "goal_id": self.goal_id,
            "primary_metric": self.primary_metric,
            "secondary_metrics": list(self.secondary_metrics),
            "avoid_metrics": list(self.avoid_metrics),
            "goal_text": self.goal_text,
            "maximize": self.maximize,
        }


BUILTIN_SYSTEM_GOALS: dict[str, SystemGoal] = {
    "full_score": SystemGoal(
        goal_id="full_score",
        primary_metric="score",
        secondary_metrics=("total_crack_surface", "residual_load_capacity", "edge_artifact_score"),
        avoid_metrics=("edge_artifact_score", "instability_penalty"),
        goal_text="Improve the full Tetris-52 FEM score without exploiting edge artifacts.",
        maximize=True,
    ),
    "crack_surface": SystemGoal(
        goal_id="crack_surface",
        primary_metric="total_crack_surface",
        secondary_metrics=("score", "work_to_target_extension", "residual_load_capacity"),
        avoid_metrics=("edge_artifact_score", "instability_penalty"),
        goal_text="Focus on increasing crack-surface creation while keeping the design physically clean.",
        maximize=True,
    ),
    "work_to_extension": SystemGoal(
        goal_id="work_to_extension",
        primary_metric="work_to_target_extension",
        secondary_metrics=("score", "total_crack_surface", "energy_balance_effective_75nm"),
        avoid_metrics=("edge_artifact_score", "instability_penalty"),
        goal_text="Focus on increasing work to target extension without exploiting artifacts.",
        maximize=True,
    ),
    "residual_capacity": SystemGoal(
        goal_id="residual_capacity",
        primary_metric="residual_load_capacity",
        secondary_metrics=("score", "total_crack_surface", "work_to_target_extension"),
        avoid_metrics=("edge_artifact_score", "instability_penalty"),
        goal_text="Focus on preserving residual load capacity while tracking the full FEM score.",
        maximize=True,
    ),
    "stability": SystemGoal(
        goal_id="stability",
        primary_metric="largest_snap_nm",
        secondary_metrics=("score", "stable_crack_growth", "residual_load_capacity"),
        avoid_metrics=("instability_penalty", "edge_artifact_score"),
        goal_text="Focus on reducing large unstable crack jumps while preserving useful score terms.",
        maximize=False,
    ),
    "edge_clean": SystemGoal(
        goal_id="edge_clean",
        primary_metric="edge_artifact_score",
        secondary_metrics=("score", "total_crack_surface", "residual_load_capacity"),
        avoid_metrics=("edge_artifact_score", "off_path_penalty", "instability_penalty"),
        goal_text="Focus on suppressing edge artifacts while maintaining acceptable FEM score.",
        maximize=False,
    ),
}

DEFAULT_SYSTEM_GOAL = BUILTIN_SYSTEM_GOALS["full_score"]


def normalize_system_goal(goal: str | dict[str, Any] | SystemGoal | None) -> SystemGoal:
    """Return a validated system goal.

    ``goal`` may be a built-in goal id, a dict with the required goal fields,
    an existing ``SystemGoal``, or ``None`` for the default full-score goal.
    """
    if goal is None or goal == "":
        return DEFAULT_SYSTEM_GOAL
    if isinstance(goal, SystemGoal):
        return goal
    if isinstance(goal, str):
        key = goal.strip()
        if key.startswith("{"):
            return normalize_system_goal(json.loads(key))
        if key in BUILTIN_SYSTEM_GOALS:
            return BUILTIN_SYSTEM_GOALS[key]
        raise ValueError(f"unknown system goal: {goal}")
    if isinstance(goal, dict):
        goal_id = str(goal.get("goal_id") or "").strip()
        primary = str(goal.get("primary_metric") or "").strip()
        text = str(goal.get("goal_text") or "").strip()
        if not goal_id or not primary or not text:
            raise ValueError("custom system goal requires goal_id, primary_metric, and goal_text")
        return SystemGoal(
            goal_id=goal_id,
            primary_metric=primary,
            secondary_metrics=tuple(str(x) for x in goal.get("secondary_metrics", []) if str(x)),
            avoid_metrics=tuple(str(x) for x in goal.get("avoid_metrics", []) if str(x)),
            goal_text=text,
            maximize=bool(goal.get("maximize", True)),
        )
    raise TypeError(f"unsupported system goal type: {type(goal).__name__}")


def artifact_header(*, protocol: str, artifact_role: str, audience: str, can_feed_agent: bool) -> dict[str, Any]:
    return {
        "protocol": protocol,
        "artifact_role": artifact_role,
        "audience": audience,
        "can_feed_agent": bool(can_feed_agent),
    }


def assert_agent_safe_artifact(artifact: dict[str, Any]) -> None:
    if artifact.get("artifact_role") == ARTIFACT_HUMAN_AUDIT or artifact.get("audience") == "human":
        raise ValueError("human audit artifacts must not be loaded into agent memory")
    if artifact.get("can_feed_agent") is False:
        raise ValueError("artifact is explicitly marked can_feed_agent=false")
