"""Neutral prior-observation packs for the Tetris-52 agent protocol."""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_ROOT_ENV = "MATERIAL_GAME_HPC_ROOT"
KNOWLEDGE_MODES = ("none", "random_cluster_v1")
RANDOM_CLUSTER_DIR = "knowledge_random_cluster_v1"


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _fmt(value: Any, digits: int = 4) -> str:
    try:
        value_f = float(value)
    except (TypeError, ValueError):
        return "n/a"
    if abs(value_f) >= 1.0e4 or (value_f != 0.0 and abs(value_f) < 1.0e-3):
        return f"{value_f:.{digits}e}"
    return f"{value_f:.{digits}f}"


def _design_ascii_from_cells(cells: Any) -> list[str]:
    if not isinstance(cells, list):
        return []
    rows: list[str] = []
    for row in reversed(cells):
        if isinstance(row, list):
            rows.append("".join(str(int(value)) for value in row))
    return rows


def default_hpc_root() -> Path:
    env_value = os.environ.get(KNOWLEDGE_ROOT_ENV)
    if env_value:
        return Path(env_value).expanduser().resolve()
    return (
        REPO_ROOT.parent
        / "lammps_dev_fem/test/fem_cst_patch/material_design_game_HPC"
    ).resolve()


def _latest_result_root(root: Path) -> Path | None:
    results_root = root / "results"
    if not results_root.exists():
        return None
    candidates = [path for path in results_root.iterdir() if path.is_dir()]
    if not candidates:
        return None
    return sorted(candidates)[-1]


def _source_paths(root: Path) -> tuple[Path, Path, Path]:
    result_root = _latest_result_root(root)
    if result_root is None:
        raise FileNotFoundError(f"random_cluster_v1 results directory not found under {root}")
    suite_path = root / "suite_knowledge_random_cluster_v1.json"
    if not suite_path.exists():
        suite_path = result_root / "suite_knowledge_random_cluster_v1.json"
    results_csv = result_root / "knowledge_random_cluster_documented_results.csv"
    if not results_csv.exists():
        results_csv = result_root / "knowledge_random_cluster_v1_results.csv"
    missing = [path for path in (suite_path, results_csv) if not path.exists()]
    if missing:
        raise FileNotFoundError("missing random_cluster_v1 knowledge files: " + "; ".join(str(path) for path in missing))
    return result_root, suite_path, results_csv


def load_neutral_observation_context(mode: str, *, hpc_root: Path | None = None) -> tuple[str, dict[str, str]]:
    """Load a neutral FEM-observation pack for agent prompt context.

    The returned text intentionally avoids design recommendations. It exposes
    prior 54-cell random-cluster observations so the agent can infer a physics
    prior, while preserving the Tetris-52 comparison boundary.
    """

    if mode not in KNOWLEDGE_MODES:
        raise ValueError(f"Unsupported Tetris knowledge mode: {mode}")
    if mode == "none":
        return "No prior FEM observation examples are provided for this round.\n", {}

    root = (hpc_root or default_hpc_root()) / RANDOM_CLUSTER_DIR
    result_root, suite_path, results_csv = _source_paths(root)
    suite = _load_json(suite_path)
    rows = _read_csv(results_csv)
    cases_by_id = {case["case_id"]: case for case in suite.get("cases", [])}

    lines = [
        "# Neutral Prior Observation Pack: random_cluster_v1",
        "",
        "Role for the Tetris-52 agent:",
        "",
        "- These are prior FEM observations from the same 20 x 9 fracture game and loading setup.",
        "- They use 54 phase-2 cells and unrestricted random-cluster geometry, while the current task uses 52 cells packed as 13 tetrominoes.",
        "- Use these as qualitative physics observations, not as templates to copy and not as proof that any motif will work in Tetris-52.",
        "- Do not import named mechanisms from this pack. Infer cautious hypotheses from input map, crack map, score terms, and morphology descriptors.",
        "- In your recipe, make the resulting design subspace low-dimensional and executable by the Tetris harness.",
        "",
        "## Compact Observation Table",
        "",
        "| case | family | score | mode | ext nm | crack-row p2 | clusters | largest | interface | residual | snap nm | edge artifact | instability |",
        "|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| `{row.get('case_id', '')}` | `{row.get('family', '')}` | {_fmt(row.get('score'))} | "
            f"`{row.get('failure_mode', '')}` | {_fmt(row.get('final_crack_extension_nm'))} | "
            f"{_fmt(row.get('crack_row_phase2_count'))} | {_fmt(row.get('cluster_count'))} | "
            f"{_fmt(row.get('largest_cluster'))} | {_fmt(row.get('interface_penalty'))} | "
            f"{_fmt(row.get('axis_residual_load_capacity'))} | {_fmt(row.get('largest_snap_nm'))} | "
            f"{_fmt(row.get('edge_artifact_score'))} | {_fmt(row.get('instability_penalty'))} |"
        )

    lines.extend(
        [
            "",
            "## Observation Cards",
            "",
            "Each card is intentionally formatted as observation only: input geometry, FEM outcome, and crack map.",
            "",
        ]
    )
    for index, row in enumerate(rows, start=1):
        case_id = row.get("case_id", "")
        case = cases_by_id.get(case_id, {})
        design_path = root / case.get("design", f"designs/{case_id}.json")
        episode_id = case.get("episode_id") or f"hpc_open070_quad20x9_{case_id}"
        crack_grid_path = result_root / "episodes_agent" / episode_id / "crack_path_design_grid.json"

        design_ascii: list[str] = []
        combined_ascii: list[str] = []
        crack_summary: dict[str, Any] = {}
        if crack_grid_path.exists():
            grid = _load_json(crack_grid_path)
            design_ascii = [str(item) for item in grid.get("material_ascii", [])]
            combined_ascii = [str(item) for item in grid.get("combined_material_crack_ascii", [])]
            if isinstance(grid.get("summary"), dict):
                crack_summary = grid["summary"]
        if not design_ascii and design_path.exists():
            design_ascii = _design_ascii_from_cells(_load_json(design_path).get("cells"))

        lines.extend(
            [
                f"### Observation {index}: `{case_id}`",
                "",
                f"- family: `{row.get('family', case.get('family', ''))}`",
                f"- phase-2 cells in source example: `{case.get('phase2_count', 54)}`",
                f"- score: `{_fmt(row.get('score'))}`",
                f"- failure mode: `{row.get('failure_mode', '')}`",
                f"- final crack extension: `{_fmt(row.get('final_crack_extension_nm'))}` nm",
                f"- largest snap: `{_fmt(row.get('largest_snap_nm'))}` nm",
                f"- clusters: `{_fmt(row.get('cluster_count'))}`; largest cluster: `{_fmt(row.get('largest_cluster'))}`",
                f"- crack-row phase-2 count: `{_fmt(row.get('crack_row_phase2_count'))}`",
                f"- tip-neighborhood phase-2 count: `{_fmt(row.get('tip_neighborhood_phase2_count'))}`",
                f"- interface penalty: `{_fmt(row.get('interface_penalty'))}`",
                f"- edge artifact score: `{_fmt(row.get('edge_artifact_score'))}`",
                f"- instability penalty: `{_fmt(row.get('instability_penalty'))}`",
                "",
                "Score axes:",
                "",
                "| axis | value |",
                "|---|---:|",
                f"| energy_absorption | {_fmt(row.get('axis_energy_absorption'))} |",
                f"| total_crack_surface | {_fmt(row.get('axis_total_crack_surface'))} |",
                f"| stable_crack_growth | {_fmt(row.get('axis_stable_crack_growth'))} |",
                f"| peak_strength | {_fmt(row.get('axis_peak_strength'))} |",
                f"| residual_load_capacity | {_fmt(row.get('axis_residual_load_capacity'))} |",
                f"| manufacturing_simplicity | {_fmt(row.get('axis_manufacturing_simplicity'))} |",
                "",
                "Input design map:",
                "",
                "```text",
                *(design_ascii or ["<missing design map>"]),
                "```",
                "",
                "FEM material-crack map:",
                "",
                "```text",
                *(combined_ascii or ["<missing crack map>"]),
                "```",
                "",
                "Crack-map summary:",
                "",
                f"- active cells: `{crack_summary.get('active_cell_count', 'n/a')}`",
                f"- main-crack cells: `{crack_summary.get('main_crack_cell_count', 'n/a')}`",
                f"- secondary/off-path cells: `{crack_summary.get('secondary_or_off_path_cell_count', 'n/a')}`",
                f"- edge-crack cells: `{crack_summary.get('edge_crack_cell_count', 'n/a')}`",
                "",
            ]
        )

    return "\n".join(lines).rstrip() + "\n", {
        "suite": str(suite_path),
        "documented_results_csv": str(results_csv),
        "result_root": str(result_root),
    }
