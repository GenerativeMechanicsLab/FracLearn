from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .io import load_yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = REPO_ROOT / "configs/game_v0.yaml"
EXPERIMENT_ROOT_ENV = "MATERIAL_AGENT_EXPERIMENT_ROOT"


def experiment_root() -> Path:
    value = os.environ.get(EXPERIMENT_ROOT_ENV)
    if value:
        return Path(value).expanduser().resolve()
    return REPO_ROOT / "experiments"


@dataclass(frozen=True)
class GameConfig:
    raw: dict[str, Any]
    path: Path

    @property
    def backend_root(self) -> Path:
        backend = self.raw["backend"]
        value = os.environ.get(backend["root_env"], backend["default_root"])
        return Path(value).expanduser().resolve()

    @property
    def backend_python(self) -> Path:
        backend = self.raw["backend"]
        value = os.environ.get(backend["python_env"], backend["default_python"])
        return Path(value).expanduser()

    @property
    def backend_lammps(self) -> Path:
        backend = self.raw["backend"]
        value = os.environ.get(backend.get("lammps_env", ""))
        if value:
            return Path(value).expanduser().resolve()
        if backend.get("default_lammps"):
            return Path(backend["default_lammps"]).expanduser().resolve()
        return (self.backend_root / backend["lammps_relative"]).resolve()

    @property
    def backend_mpirun(self) -> str:
        backend = self.raw["backend"]
        value = os.environ.get(backend.get("mpirun_env", ""))
        return value or backend.get("default_mpirun", "mpiexec.mpich")

    @property
    def backend_episodes_root(self) -> Path:
        evaluation = self.raw["evaluation"]
        env_name = evaluation.get("backend_episodes_root_env", "MATERIAL_GAME_EPISODES_ROOT")
        value = os.environ.get(env_name, "")
        if value:
            return Path(value).expanduser().resolve()
        return (self.backend_root / evaluation["backend_episodes_subdir"]).resolve()

    @property
    def cache_path(self) -> Path:
        path = Path(self.raw["evaluation"]["cache_path"])
        if not path.is_absolute():
            path = REPO_ROOT / path
        return path

    @property
    def design_grid(self) -> tuple[int, int]:
        design = self.raw["design"]
        return int(design["grid_nx"]), int(design["grid_ny"])

    @property
    def phase2_count(self) -> int:
        return int(self.raw["design"]["exact_phase2_count"])

    @property
    def phase_fraction_target(self) -> float:
        return float(self.raw["design"]["phase_fraction_target"])


def load_config(path: Path | None = None) -> GameConfig:
    config_path = (path or DEFAULT_CONFIG).expanduser().resolve()
    return GameConfig(raw=load_yaml(config_path), path=config_path)
