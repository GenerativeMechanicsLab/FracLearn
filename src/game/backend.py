from __future__ import annotations

import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path

from .config import GameConfig


@dataclass(frozen=True)
class BackendCommand:
    command: list[str]
    episode_dir: Path

    def shell_string(self) -> str:
        return " ".join(shlex.quote(part) for part in self.command)


def _append_optional(command: list[str], protocol: dict, key: str, flag: str) -> None:
    value = protocol.get(key)
    if value is not None:
        command.extend([flag, str(value)])


def build_real_backend_command(
    *,
    config: GameConfig,
    design_path: Path,
    episode_id: str,
    overwrite: bool = True,
) -> BackendCommand:
    backend_root = config.backend_root
    protocol = config.raw["protocol"]
    episodes_root = config.backend_episodes_root
    episode_dir = episodes_root / episode_id
    command = [
        str(config.backend_python),
        str(backend_root / "run_episode.py"),
        str(design_path.resolve()),
        "--episode-id",
        episode_id,
        "--episodes-dir",
        str(episode_dir.parent),
        "--phase-library",
        str(backend_root / protocol["phase_library"]),
        "--mesh-a",
        str(protocol["mesh_a"]),
        "--mesh-topology",
        str(protocol["mesh_topology"]),
        "--design-map-mode",
        str(protocol["design_map_mode"]),
        "--expected-phase-fraction",
        str(config.phase_fraction_target),
        "--surf-open-max-nm",
        str(protocol["surf_open_max_nm"]),
        "--surf-d-nm",
        str(protocol["surf_d_nm"]),
        "--surf-center-start-nm",
        str(protocol["surf_center_start_nm"]),
        "--surf-center-end-frac",
        str(protocol["surf_center_end_frac"]),
        "--n-ramp-steps",
        str(protocol["n_ramp_steps"]),
        "--n-surf-steps",
        str(protocol["n_surf_steps"]),
        "--min-style",
        str(protocol.get("min_style", "cg")),
        "--min-line",
        str(protocol.get("min_line", "quadratic")),
        "--target-extension-nm",
        str(protocol["target_extension_nm"]),
        "--mpi-procs",
        str(protocol["mpi_procs"]),
        "--lammps",
        str(config.backend_lammps),
        "--mpirun",
        config.backend_mpirun,
    ]
    for key, flag in [
        ("relax_fmax_tol", "--relax-fmax-tol"),
        ("polish_min_cycles", "--polish-min-cycles"),
        ("polish_dmax_scale", "--polish-dmax-scale"),
        ("polish_ftol_scale", "--polish-ftol-scale"),
        ("polish_fmax_tol", "--polish-fmax-tol"),
    ]:
        _append_optional(command, protocol, key, flag)
    if protocol.get("adaptive_loading", False):
        command.append("--adaptive-loading")
        for key, flag in [
            ("adaptive_max_broken_delta", "--adaptive-max-broken-delta"),
            ("adaptive_snap_accept_attempts", "--adaptive-snap-accept-attempts"),
            ("adaptive_snap_accept_ratio", "--adaptive-snap-accept-ratio"),
            ("adaptive_min_increment_ang", "--adaptive-min-increment-ang"),
            ("adaptive_max_attempts_per_target", "--adaptive-max-attempts-per-target"),
            ("adaptive_max_accepted_steps", "--adaptive-max-accepted-steps"),
            ("adaptive_terminal_y_span_fraction", "--adaptive-terminal-y-span-fraction"),
        ]:
            _append_optional(command, protocol, key, flag)
        if protocol.get("stop_at_terminal_fracture", False):
            command.append("--stop-at-terminal-fracture")
    if overwrite:
        command.append("--overwrite")
    return BackendCommand(command=command, episode_dir=episode_dir)


def run_backend(command: BackendCommand, timeout: float | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command.command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=timeout,
    )
