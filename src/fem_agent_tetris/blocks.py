"""Tetromino geometry primitives for the Tetris-52 protocol."""

from __future__ import annotations

from typing import Any


GRID_NX = 20
GRID_NY = 9
BLOCK_COUNT = 13
PHASE2_COUNT = 52
ALLOWED_SHAPES = ("I", "O", "T", "L", "J", "S", "Z")
ALLOWED_ROTATIONS = (0, 90, 180, 270)


BASE_SHAPES: dict[str, tuple[tuple[int, int], ...]] = {
    "I": ((0, 0), (1, 0), (2, 0), (3, 0)),
    "O": ((0, 0), (1, 0), (0, 1), (1, 1)),
    "T": ((0, 0), (1, 0), (2, 0), (1, 1)),
    "L": ((0, 0), (0, 1), (0, 2), (1, 2)),
    "J": ((1, 0), (1, 1), (1, 2), (0, 2)),
    "S": ((1, 0), (2, 0), (0, 1), (1, 1)),
    "Z": ((0, 0), (1, 0), (1, 1), (2, 1)),
}


def normalize_rotation(value: Any) -> int:
    """Return a canonical 0/90/180/270 rotation or raise ValueError."""
    if isinstance(value, str):
        value = value.strip().replace("deg", "")
    rotation = int(value)
    rotation %= 360
    if rotation not in ALLOWED_ROTATIONS:
        raise ValueError(f"rotation must be one of {ALLOWED_ROTATIONS}, got {value!r}")
    return rotation


def rotated_shape(shape: str, rotation: int) -> tuple[tuple[int, int], ...]:
    """Return normalized block-local cells for a shape and rotation."""
    shape = shape.upper()
    if shape not in BASE_SHAPES:
        raise ValueError(f"unknown tetromino shape: {shape!r}")
    rotation = normalize_rotation(rotation)
    cells = list(BASE_SHAPES[shape])
    for _ in range(rotation // 90):
        cells = [(y, -x) for x, y in cells]
    min_x = min(x for x, _ in cells)
    min_y = min(y for _, y in cells)
    normalized = sorted((x - min_x, y - min_y) for x, y in cells)
    return tuple(normalized)


def placement_cells(block: dict[str, Any], *, dx: int = 0, dy: int = 0) -> list[list[int]]:
    """Return global cells for a block dictionary with optional translation."""
    shape = str(block["shape"]).upper()
    rotation = normalize_rotation(block.get("rotation", 0))
    anchor = block.get("anchor", [0, 0])
    if not isinstance(anchor, list) or len(anchor) != 2:
        raise ValueError("anchor must be [x, y]")
    x0 = int(anchor[0]) + int(dx)
    y0 = int(anchor[1]) + int(dy)
    return [[x0 + x, y0 + y] for x, y in rotated_shape(shape, rotation)]


def cells_to_ascii(cells: set[tuple[int, int]], *, nx: int = GRID_NX, ny: int = GRID_NY) -> list[str]:
    """Render phase-2 cells as a compact 9-row ASCII map."""
    rows: list[str] = []
    for y in range(ny):
        rows.append("".join("2" if (x, y) in cells else "." for x in range(nx)))
    return rows


def blocks_to_label_ascii(blocks: list[dict[str, Any]], *, nx: int = GRID_NX, ny: int = GRID_NY) -> list[str]:
    """Render block occupancy using stable single-character block labels."""
    label_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    grid = [["." for _ in range(nx)] for _ in range(ny)]
    for idx, block in enumerate(blocks):
        label = label_chars[idx % len(label_chars)]
        for x, y in block.get("cells", []):
            if 0 <= x < nx and 0 <= y < ny:
                grid[y][x] = label
    return ["".join(row) for row in grid]
