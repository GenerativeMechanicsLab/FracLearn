"""Paper-purpose Tetris-52 v2 workflow layer.

This package is a thin, isolated orchestration layer around the existing
``fem_agent_tetris`` backend. It owns v2 artifact contracts, system goals,
run-state summaries, and human-audit separation.
"""

from .contracts import (
    ARTIFACT_HUMAN_AUDIT,
    ARTIFACT_RUN_STATE,
    ARTIFACT_AGENT_MEMORY,
    DEFAULT_SYSTEM_GOAL,
    SystemGoal,
    artifact_header,
    normalize_system_goal,
)
from .learning_contract import build_learning_contract, evaluate_learning_contract
from .geometry_gate import build_geometry_gate, write_geometry_gate

__all__ = [
    "ARTIFACT_HUMAN_AUDIT",
    "ARTIFACT_RUN_STATE",
    "ARTIFACT_AGENT_MEMORY",
    "DEFAULT_SYSTEM_GOAL",
    "SystemGoal",
    "artifact_header",
    "build_learning_contract",
    "build_geometry_gate",
    "evaluate_learning_contract",
    "normalize_system_goal",
    "write_geometry_gate",
]
