from __future__ import annotations

from pathlib import Path
from typing import Any

from .backend import build_real_backend_command, run_backend
from .cache import BenchmarkCache
from .config import GameConfig
from .summary import (
    backend_failure_summary,
    cached_summary,
    dry_run_real_summary,
    invalid_summary,
    real_summary_from_backend,
)
from .validation import validate_design


class Evaluator:
    def __init__(self, config: GameConfig):
        self.config = config

    def validate(self, design: dict[str, Any]):
        nx, ny = self.config.design_grid
        return validate_design(
            design,
            grid_nx=nx,
            grid_ny=ny,
            phase_fraction_target=self.config.phase_fraction_target,
            phase2_count=self.config.phase2_count,
        )

    def evaluate_cached(self, *, design: dict[str, Any], episode_id: str) -> dict[str, Any]:
        validation = self.validate(design)
        if not validation.valid:
            return invalid_summary(episode_id=episode_id, design=design, errors=validation.errors, mode="cached")
        cache = BenchmarkCache.load(self.config.cache_path)
        return cached_summary(episode_id=episode_id, design=design, entry=cache.lookup(design))

    def evaluate_real(
        self,
        *,
        design: dict[str, Any],
        design_path: Path,
        episode_id: str,
        dry_run: bool = False,
        timeout: float | None = None,
    ) -> dict[str, Any]:
        validation = self.validate(design)
        if not validation.valid:
            return invalid_summary(episode_id=episode_id, design=design, errors=validation.errors, mode="real")
        command = build_real_backend_command(config=self.config, design_path=design_path, episode_id=episode_id)
        if dry_run:
            return dry_run_real_summary(
                episode_id=episode_id,
                design=design,
                command=command.shell_string(),
                episode_dir=command.episode_dir,
            )
        try:
            completed = run_backend(command, timeout=timeout)
        except Exception as exc:
            return backend_failure_summary(
                episode_id=episode_id,
                design=design,
                command=command.shell_string(),
                returncode=None,
                output=repr(exc),
            )
        result_path = command.episode_dir / "result.json"
        if completed.returncode != 0 or not result_path.exists():
            return backend_failure_summary(
                episode_id=episode_id,
                design=design,
                command=command.shell_string(),
                returncode=completed.returncode,
                output=completed.stdout or "",
            )
        return real_summary_from_backend(
            episode_id=episode_id,
            design=design,
            backend_result_path=result_path,
            command=command.shell_string(),
        )

