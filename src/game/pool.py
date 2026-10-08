from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .io import load_json


@dataclass
class DesignPool:
    pool_id: str
    path: Path
    candidates: list[dict[str, Any]]

    @classmethod
    def load(cls, path: Path) -> "DesignPool":
        raw = load_json(path)
        return cls(pool_id=raw["pool_id"], path=path, candidates=raw["candidates"])

    def by_id(self) -> dict[str, dict[str, Any]]:
        return {candidate["candidate_id"]: candidate for candidate in self.candidates}

    def select_design(self, candidate_id: str, *, design_id: str | None = None) -> dict[str, Any]:
        candidate = self.by_id()[candidate_id]
        design = dict(candidate["design"])
        design["cells"] = [list(row) for row in candidate["design"]["cells"]]
        design["design_id"] = design_id or f"pool_choice_{candidate_id.lower()}"
        return design


def compact_pool_for_prompt(pool: DesignPool) -> list[dict[str, Any]]:
    return [
        {
            "candidate_id": candidate["candidate_id"],
            "grid_nx": candidate["design"]["grid_nx"],
            "grid_ny": candidate["design"]["grid_ny"],
            "phase_fraction_target": candidate["design"]["phase_fraction_target"],
            "cells": candidate["design"]["cells"],
        }
        for candidate in pool.candidates
    ]


def available_compact_pool_for_prompt(pool: DesignPool, unavailable_candidate_ids: set[str]) -> list[dict[str, Any]]:
    return [
        item
        for item in compact_pool_for_prompt(pool)
        if item["candidate_id"] not in unavailable_candidate_ids
    ]


def redact_summary_for_agent(summary: dict[str, Any]) -> dict[str, Any]:
    """Remove benchmark names while preserving feedback useful for design reasoning."""
    crack_grid = summary.get("crack_path_design_grid")
    if isinstance(crack_grid, dict):
        crack_grid = {
            "row_order": crack_grid.get("row_order"),
            "legend": crack_grid.get("legend"),
            "material_ascii": crack_grid.get("material_ascii"),
            "crack_activity_ascii": crack_grid.get("crack_activity_ascii"),
            "combined_material_crack_ascii": crack_grid.get("combined_material_crack_ascii"),
            "summary": crack_grid.get("summary", {}),
        }
    return {
        "episode_id": summary["episode_id"],
        "candidate_id": summary.get("candidate_id"),
        "status": summary["status"],
        "score": summary.get("score"),
        "failure_mode": summary.get("failure_mode"),
        "score_terms": summary.get("score_terms", {}),
        "metrics": {
            key: summary.get("metrics", {}).get(key)
            for key in [
                "g_eff_75_j_m2",
                "crack_surface_length_nm",
                "extension_nm",
                "peak_force_nN",
                "largest_snap_nm",
                "edge_frac",
                "off_path_frac",
                "interface_penalty",
                "terminal",
                "mode",
            ]
        },
        "crack_path_design_grid": crack_grid,
        "feedback_text": (
            f"Candidate {summary.get('candidate_id')} returned status={summary['status']}, "
            f"score={summary.get('score')}, failure_mode={summary.get('failure_mode')}."
        ),
    }
