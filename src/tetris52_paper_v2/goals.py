"""Goal-aware ranking utilities for Tetris-52 v2."""

from __future__ import annotations

from typing import Any

from .contracts import SystemGoal, normalize_system_goal


def metric_value(record: dict[str, Any], metric: str) -> float | None:
    """Extract a scalar metric from a feedback/design record."""
    if metric in record and isinstance(record.get(metric), (int, float)):
        return float(record[metric])
    terms = record.get("score_terms") if isinstance(record.get("score_terms"), dict) else {}
    metrics = record.get("metrics") if isinstance(record.get("metrics"), dict) else {}
    aliases = {
        "total_crack_surface": ("total_crack_surface", "crack_surface_creation", "term_total_crack_surface"),
        "largest_snap_nm": ("largest_snap_nm", "metric_largest_snap_nm"),
    }
    for key in aliases.get(metric, (metric, f"term_{metric}", f"metric_{metric}")):
        for source in (record, terms, metrics):
            value = source.get(key) if isinstance(source, dict) else None
            if isinstance(value, (int, float)):
                return float(value)
    return None


def objective_value(record: dict[str, Any], goal: str | dict[str, Any] | SystemGoal | None = None) -> float | None:
    system_goal = normalize_system_goal(goal)
    return metric_value(record, system_goal.primary_metric)


def sort_by_goal(records: list[dict[str, Any]], goal: str | dict[str, Any] | SystemGoal | None = None) -> list[dict[str, Any]]:
    system_goal = normalize_system_goal(goal)
    scored = [(record, objective_value(record, system_goal)) for record in records]
    scored = [(record, value) for record, value in scored if value is not None]
    return [
        record
        for record, _ in sorted(
            scored,
            key=lambda item: item[1],
            reverse=system_goal.maximize,
        )
    ]
