"""Bridge compiled Tetris-52 variants to backend design JSON."""

from __future__ import annotations

import re
from copy import deepcopy
from pathlib import Path
from typing import Any

from game.config import GameConfig
from game.validation import validate_design

from .blocks import GRID_NX, GRID_NY, PHASE2_COUNT


TETRIS52_PHASE_FRACTION = PHASE2_COUNT / float(GRID_NX * GRID_NY)
TETRIS52_FEM_PROTOCOL = "tetris52_fem_v1"


def safe_id(value: str) -> str:
    """Return a filesystem/backend friendly identifier."""
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "_", value.strip())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    return cleaned or "tetris_variant"


def tetris_variant_to_design(variant: dict[str, Any], *, design_id: str | None = None) -> dict[str, Any]:
    """Convert a compiled Tetris variant to backend design JSON.

    The Tetris compiler stores phase-2 cells as `(x, y)` design-grid
    coordinates. The backend design file is the same `20 x 9` row-major grid
    shape used by the existing material-design game, but with an exact 52-cell
    phase-2 budget and `phase_fraction_target = 52 / 180`.
    """
    cells = [[1 for _ in range(GRID_NX)] for _ in range(GRID_NY)]
    for coord in variant.get("phase2_cells", []):
        if not isinstance(coord, (list, tuple)) or len(coord) != 2:
            raise ValueError(f"invalid phase2 cell coordinate: {coord!r}")
        ix, iy = int(coord[0]), int(coord[1])
        if not (0 <= ix < GRID_NX and 0 <= iy < GRID_NY):
            raise ValueError(f"phase2 cell out of bounds: {coord!r}")
        cells[iy][ix] = 2
    out = {
        "design_id": design_id or safe_id(str(variant.get("variant_id", "tetris_variant"))),
        "grid_nx": GRID_NX,
        "grid_ny": GRID_NY,
        "phase_fraction_target": TETRIS52_PHASE_FRACTION,
        "cells": cells,
    }
    validation = validate_design(
        out,
        grid_nx=GRID_NX,
        grid_ny=GRID_NY,
        phase_fraction_target=TETRIS52_PHASE_FRACTION,
        phase2_count=PHASE2_COUNT,
    )
    if not validation.valid:
        raise ValueError("invalid Tetris-52 backend design:\n  - " + "\n  - ".join(validation.errors))
    return out


def tetris52_config(base: GameConfig, *, mpi_procs: int | None = None) -> GameConfig:
    """Return a config copy for 52-cell Tetris FEM comparison."""
    raw = deepcopy(base.raw)
    raw.setdefault("design", {})["exact_phase2_count"] = PHASE2_COUNT
    raw.setdefault("design", {})["phase_fraction_target"] = TETRIS52_PHASE_FRACTION
    raw.setdefault("score", {})["comparison_protocol"] = TETRIS52_FEM_PROTOCOL
    if mpi_procs is not None:
        raw.setdefault("protocol", {})["mpi_procs"] = int(mpi_procs)
    return GameConfig(raw=raw, path=base.path)


def load_tetris_round(round_dir: Path) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Load recipe, compiled variants, and geometry feedback for one Tetris round."""
    recipe_path = round_dir / "agent_region_output.json"
    if not recipe_path.exists():
        recipe_path = round_dir / "agent_output.json"
    compiled_path = round_dir / "compiled_variants.json"
    feedback_path = round_dir / "geometry_mock_feedback.json"
    if not compiled_path.exists():
        raise FileNotFoundError(f"compiled variants not found: {compiled_path}")
    import json

    recipe = json.loads(recipe_path.read_text(encoding="utf-8")) if recipe_path.exists() else {}
    compiled = json.loads(compiled_path.read_text(encoding="utf-8"))
    feedback = json.loads(feedback_path.read_text(encoding="utf-8")) if feedback_path.exists() else {}
    return recipe, compiled, feedback
