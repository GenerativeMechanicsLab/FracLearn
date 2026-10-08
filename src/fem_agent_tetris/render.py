"""Render Tetris-52 variants for visual inspection."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from matplotlib import pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle

from .blocks import GRID_NX, GRID_NY


PHASE1_COLOR = "#f4f2ec"
PHASE2_COLOR = "#4f8bb8"
GRID_COLOR = "#c8c4bb"
BLOCK_EDGE = "#18364a"
INVALID_COLOR = "#c94b4b"
CRACK_GUIDE_COLOR = "#303030"


def _draw_variant(ax: Any, variant: dict[str, Any], *, title: str | None = None) -> None:
    cells = {(int(x), int(y)) for x, y in variant.get("phase2_cells", [])}
    data = [[1 if (x, y) in cells else 0 for x in range(GRID_NX)] for y in range(GRID_NY)]
    ax.imshow(data, cmap=ListedColormap([PHASE1_COLOR, PHASE2_COLOR]), vmin=0, vmax=1, origin="upper")
    for x in range(GRID_NX + 1):
        ax.axvline(x - 0.5, color=GRID_COLOR, lw=0.45, zorder=3)
    for y in range(GRID_NY + 1):
        ax.axhline(y - 0.5, color=GRID_COLOR, lw=0.45, zorder=3)
    ax.plot([-0.5, 4.5], [4, 4], color=CRACK_GUIDE_COLOR, lw=1.1, linestyle="--", zorder=5)
    ax.scatter([0], [4], marker=">", s=22, color=CRACK_GUIDE_COLOR, zorder=6)
    for idx, block in enumerate(variant.get("blocks", [])):
        label = chr(ord("A") + idx)
        for x, y in block.get("cells", []):
            if 0 <= x < GRID_NX and 0 <= y < GRID_NY:
                ax.add_patch(Rectangle((x - 0.5, y - 0.5), 1, 1, facecolor="none", edgecolor=BLOCK_EDGE, lw=0.8, zorder=7))
                ax.text(x, y, label, ha="center", va="center", fontsize=6.5, color="white", weight="bold", zorder=8)
            else:
                ax.scatter([x], [y], color=INVALID_COLOR, s=18, zorder=9)
    ax.set_xlim(-0.5, GRID_NX - 0.5)
    ax.set_ylim(GRID_NY - 0.5, -0.5)
    ax.set_xticks(range(GRID_NX))
    ax.set_yticks(range(GRID_NY))
    ax.tick_params(labelsize=6, length=0)
    if title:
        ax.set_title(title, fontsize=8, pad=3)
    if not variant.get("valid", False):
        ax.text(
            GRID_NX - 0.75,
            -0.2,
            "INVALID",
            ha="right",
            va="top",
            color=INVALID_COLOR,
            fontsize=8,
            weight="bold",
            zorder=10,
        )


def render_variant_png(variant: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8.0, 3.8), dpi=170)
    title = f"{variant['variant_id']} | valid={variant['valid']} | cells={len(variant.get('phase2_cells', []))}"
    _draw_variant(ax, variant, title=title)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def render_family_montage(variants: list[dict[str, Any]], path: Path, *, columns: int = 3) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not variants:
        return
    columns = max(1, min(columns, len(variants)))
    rows = math.ceil(len(variants) / columns)
    fig, axes = plt.subplots(rows, columns, figsize=(4.6 * columns, 2.4 * rows), dpi=170)
    if rows == 1 and columns == 1:
        axes_list = [axes]
    elif rows == 1 or columns == 1:
        axes_list = list(axes)
    else:
        axes_list = [ax for row in axes for ax in row]
    for ax, variant in zip(axes_list, variants):
        dof_keys = ",".join(variant.get("dof_state", {}).keys()) or "fixed"
        _draw_variant(ax, variant, title=f"{variant['variant_index']:02d} {dof_keys} valid={variant['valid']}")
    for ax in axes_list[len(variants) :]:
        ax.axis("off")
    fig.suptitle("Tetris-52 family montage: block labels, phase map, and initial crack guide", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def render_family_figures(round_dir: Path, expanded: dict[str, Any]) -> dict[str, str]:
    figures_dir = round_dir / "figures"
    paths: dict[str, str] = {}
    for variant in expanded["variants"]:
        path = figures_dir / f"{variant['variant_id']}.png"
        render_variant_png(variant, path)
        paths[variant["variant_id"]] = str(path.relative_to(round_dir))
    montage = figures_dir / "family_montage.png"
    render_family_montage(expanded["variants"], montage)
    paths["family_montage"] = str(montage.relative_to(round_dir))
    return paths
