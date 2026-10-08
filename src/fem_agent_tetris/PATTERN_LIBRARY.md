# Tetris Region Pattern Library

This document defines the geometry-only pattern language for
`tetris_region_recipe_v1`. The agent owns the physical hypothesis and region
placement. The harness owns legal tetromino packing inside each declared
region.

The patterns below do not claim fracture performance. They are shape
primitives used to turn an agent's approximate design subspace into concrete,
valid 13-block / 52-cell Tetris designs.

For a candidate tetromino with centroid `(cx, cy)` in an agent-declared region
`[x0, x1] x [y0, y1]`, the compiler uses normalized coordinates:

```text
u = (cx - x0) / (x1 - x0)
v = (cy - y0) / (y1 - y0)
```

The score is a pre-FEM geometry score. Lower values are preferred during
placement search. Collision avoidance, grid bounds, exact block count, exact
phase-2 count, and continuous-wall avoidance are enforced separately.

For traceability, `tetris_region_recipe_v1` recipes use at most three regions:

```text
primary material region
optional empty_cluster region
optional secondary/context material region
```

This keeps the mechanism readable from one figure and makes DOF effects easier
to audit.

## `empty_cluster`

Definition: a zero-budget forbidden region that must remain phase-1/empty. It
does not place tetrominoes. Instead, it masks cells that later material regions
cannot occupy.

Typical pattern, where `o` marks the protected empty cells:

```text
....##....
....oo....
....oo....
....##....
```

Score:

```text
S = 0
```

Compiler action:

```text
for every cell in the empty_cluster rectangle:
    forbid phase-2 placement
```

Use this when a mechanism needs an explicit void, gap, corridor, notch-like
space, or separation between positive material regions.

## `compact_cluster`

Definition: blocks are placed close together around the center of the declared
region.

Typical pattern:

```text
........
...##...
..####..
...##...
........
```

Score:

```text
S = sqrt((u - 0.5)^2 + (v - 0.5)^2)
```

## `fragmented_cloud`

Definition: blocks are separated across the region, without a strong lane or
band structure.

Typical pattern:

```text
.#....#.
....##..
..#.....
......#.
```

Score:

```text
S_first = 0.2 * distance_to_center
S_next  = base_score - nearest_centroid_distance_to_already_placed_blocks
```

This makes the first block neutral and then encourages later blocks to spread
away from existing placements.

## `horizontal_band`

Definition: blocks form a horizontal zone through the declared region.

Typical pattern:

```text
..........
..###.##..
.##..###..
..........
```

Score:

```text
S = |v - 0.5| + horizontal_orientation_penalty
```

The orientation penalty is zero when the tetromino is wider than or equal to
its height, and positive otherwise.

## `vertical_band`

Definition: blocks form a vertical zone through the declared region.

Typical pattern:

```text
...##...
...#....
..##....
...##...
...#....
```

Score:

```text
S = |u - 0.5| + vertical_orientation_penalty
```

The orientation penalty is zero when the tetromino is taller than or equal to
its width, and positive otherwise.

## `horizontal_stagger`

Definition: horizontally oriented islands alternate left/right as `y` changes.
This is an alternating-offset stack, not a diagonal drift.

Typical pattern:

```text
..###.......
....###.....
..###.......
....###.....
```

Score:

```text
lane(v) = 0.35 if level(v) is even
lane(v) = 0.65 if level(v) is odd
S = |u - lane(v)| + 0.15 * |v - 0.5| + horizontal_orientation_penalty
```

The `stagger` DOF shifts the even/odd lane assignment.

## `vertical_stagger`

Definition: vertically oriented islands alternate up/down as `x` changes, with
partial overlap in `y` when the region and block shapes permit it.

Typical pattern:

```text
..#...#..
..#.#.#..
..#.#.#..
....#....
```

Score:

```text
lane(u) = 0.35 if level(u) is even
lane(u) = 0.65 if level(u) is odd
S = |v - lane(u)| + 0.15 * |u - 0.5| + vertical_orientation_penalty
```

The `stagger` DOF shifts the even/odd lane assignment.

## `diagonal_chain`

Definition: blocks follow a diagonal trend across the declared region.

Typical pattern:

```text
##......
..##....
....##..
......##
```

Score:

```text
S = |v - u|       for positive diagonal
S = |v - (1-u)|   for negative diagonal
```

The `stagger` DOF selects diagonal direction: nonnegative values use the
positive diagonal, negative values use the negative diagonal.

## Legacy Aliases

Older debug recipes used pattern names that mixed geometry and physical intent.
They remain accepted as aliases so old experiment JSON can still compile:

```text
staggered_ladder     -> horizontal_stagger
fragmented_band      -> horizontal_band
two_window_ligament  -> horizontal_band
two_lane_horizontal  -> horizontal_band
two_lane_vertical    -> vertical_band
downstream_support   -> compact_cluster
sparse_islands       -> fragmented_cloud
```

New recipes should use the clean geometry names above.

Two-lane structures should now be expressed compositionally, for example:

```text
left_lane:       vertical_band, block_budget > 0
middle_gap:      empty_cluster, block_budget = 0
right_lane:      vertical_band, block_budget > 0
```

This makes the empty gap explicit and reviewable instead of hiding it inside a
soft score function.
