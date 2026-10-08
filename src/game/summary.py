from __future__ import annotations

from pathlib import Path
from typing import Any

from .hashing import design_hash
from .io import load_json


AXIS_KEYS = {
    "effective_fracture_energy": "axis_g_eff",
    "actual_crack_length": "axis_crack_length",
    "remaining_ligament": "axis_remaining_ligament",
    "strength": "axis_strength",
    "manufacturing_simplicity": "axis_manufacturing",
    "stable_crack_growth": "axis_stable_growth",
    "no_snap": "axis_no_snap",
    "model_reliability": "axis_model_reliability",
}


def invalid_summary(*, episode_id: str, design: dict[str, Any], errors: list[str], mode: str) -> dict[str, Any]:
    return {
        "episode_id": episode_id,
        "design_id": str(design.get("design_id", "")),
        "design_hash": None,
        "mode": mode,
        "valid_design": False,
        "status": "invalid_design",
        "score": None,
        "score_terms": {},
        "metrics": {},
        "failure_mode": None,
        "feedback_text": "Design rejected before evaluation.",
        "backend": {},
        "errors": errors,
    }


def cached_summary(*, episode_id: str, design: dict[str, Any], entry: dict[str, Any] | None) -> dict[str, Any]:
    h = design_hash(design)
    if entry is None:
        return {
            "episode_id": episode_id,
            "design_id": design["design_id"],
            "design_hash": h,
            "mode": "cached",
            "valid_design": True,
            "status": "not_in_cache",
            "score": None,
            "score_terms": {},
            "metrics": {},
            "failure_mode": None,
            "feedback_text": "Valid design is not present in the benchmark cache; run in real mode to evaluate it.",
            "backend": {},
            "errors": [],
        }

    axes = entry["axes"]
    return {
        "episode_id": episode_id,
        "design_id": design["design_id"],
        "design_hash": h,
        "mode": "cached",
        "valid_design": True,
        "status": "ok",
        "score": entry["scores"]["trial_v3"],
        "score_terms": {
            "trial_v3_physical": entry["scores"]["trial_v3_physical"],
            **{name: axes[source] for name, source in AXIS_KEYS.items()},
        },
        "metrics": entry["metrics"],
        "crack_path_design_grid": entry.get("crack_path_design_grid"),
        "failure_mode": entry["failure_mode"],
        "feedback_text": entry["feedback_text"],
        "backend": {
            "source": "benchmark_cache",
            "case_id": entry["case_id"],
            "episode_id": entry["backend_episode_id"],
        },
        "errors": [],
    }


def dry_run_real_summary(
    *,
    episode_id: str,
    design: dict[str, Any],
    command: str,
    episode_dir: Path,
) -> dict[str, Any]:
    return {
        "episode_id": episode_id,
        "design_id": design["design_id"],
        "design_hash": design_hash(design),
        "mode": "dry_run_real",
        "valid_design": True,
        "status": "dry_run",
        "score": None,
        "score_terms": {},
        "metrics": {},
        "failure_mode": None,
        "feedback_text": "Real backend command was rendered but not executed.",
        "backend": {"command": command, "episode_dir": str(episode_dir)},
        "errors": [],
    }


def real_summary_from_backend(
    *,
    episode_id: str,
    design: dict[str, Any],
    backend_result_path: Path,
    command: str,
) -> dict[str, Any]:
    result = load_json(backend_result_path)
    return {
        "episode_id": episode_id,
        "design_id": design["design_id"],
        "design_hash": design_hash(design),
        "mode": "real",
        "valid_design": bool(result.get("valid_design", False)),
        "status": "ok",
        "score_protocol": result.get("score_protocol"),
        "score": result.get("score"),
        "score_terms": result.get("score_terms", {}),
        "metrics": result.get("metrics", {}),
        "adaptive_status": result.get("adaptive_status", {}),
        "crack_path_design_grid": result.get("crack_path_design_grid"),
        "failure_mode": result.get("failure_mode"),
        "feedback_text": result.get("feedback_text", ""),
        "backend": {
            "command": command,
            "result_json": str(backend_result_path),
            "backend_episode_id": result.get("episode_id"),
        },
        "errors": [],
    }


def backend_failure_summary(
    *,
    episode_id: str,
    design: dict[str, Any],
    command: str,
    returncode: int | None,
    output: str,
) -> dict[str, Any]:
    return {
        "episode_id": episode_id,
        "design_id": design.get("design_id", ""),
        "design_hash": design_hash(design),
        "mode": "real",
        "valid_design": True,
        "status": "backend_failed",
        "score": None,
        "score_terms": {},
        "metrics": {},
        "failure_mode": None,
        "feedback_text": "Backend execution failed; inspect backend output.",
        "backend": {"command": command, "returncode": returncode, "output_tail": output[-4000:]},
        "errors": ["backend execution failed"],
    }
