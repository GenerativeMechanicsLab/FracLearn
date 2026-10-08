# Diagonal Deflector Mirror Audit

This note compares:

- `bench_open070_d10_xm20_r1s60_diagonal_deflector`
- `bench_open070_d10_xm20_r1s60_diagonal_deflector_mirror`

The issue is that their observed crack paths are not mirror-consistent even
though the design-grid files are exact upper/lower mirrors.

## Input Symmetry

At the design-grid level, the two files are exact mirrors across the midline
`y=25 nm`:

```text
grid-cell mirror mismatches: 0 / 200
```

At the element-material-map level, there are 30 mismatched elements after
reflection. They all lie exactly on `y=25 nm`, over `x=70.17-84.83 nm`. This is
a centroid-on-midline tie case: one mirrored map assigns these elements to row 5
as phase 1, while the other assigns the reflected elements as phase 2.

This is a small mismatch relative to the full designable mesh, but it is a real
symmetry violation and should be removed if we want strict mirror-pair tests.

## Fracture Evidence

The most direct fracture record is `deleted_elements.csv`, not only
`crack_path.csv`. The deleted-element comparison is:

| case | deleted elements | phase-1 deleted | phase-2 deleted | y range [nm] | mean y [nm] |
|---|---:|---:|---:|---:|---:|
| diagonal | 385 | 331 | 54 | 4.02-25.00 | 11.69 |
| diagonal mirror | 242 | 147 | 95 | 18.77-25.33 | 21.21 |

![Figure 1. Deleted elements in the diagonal pair. The hollow red markers are the reflected deleted elements from the non-mirror case.](figures/open070_diagonal_mirror_deleted_elements.png)

The reflected deleted-element set does not overlap the mirror run:

```text
reflected diagonal -> mirror nearest distance:
  mean = 16.03 nm, median = 15.77 nm, p90 = 26.23 nm

mirror -> reflected diagonal nearest distance:
  mean = 15.46 nm, median = 16.62 nm, p90 = 22.31 nm
```

So this is not just a postprocessing artifact. The actual broken-element set is
different.

## Event Sequence

The early event sequence is similar in timing but not in path selection:

| case | first deletion index | first large advances |
|---|---:|---|
| diagonal | 19 | 4.33 nm at index 24, 11.67 nm at 25, 12.67 nm at 36 |
| diagonal mirror | 16 | 7.00 nm at index 21, 7.00 nm at 24, 11.00 nm at 33 |

The diagonal case has a larger early avalanche and then deflects much farther
downward. The mirror case stays near the centerline longer and deletes more
phase-2 elements.

## Interpretation

The current evidence points to two contributors:

1. The material-map tie at `y=25 nm` breaks exact mirror symmetry downstream.
   This is fixable in mesh/material mapping.

2. The diagonal design is path-sensitive under the discrete element-deletion
   fracture rule. Once the crack chooses one branch near a material interface,
   later deletion history is irreversible. Small asymmetries can therefore
   produce a different final path. The upper/lower-half cases are much more
   symmetric, so the loading boundary condition is not the primary suspect.

For scoring, the diagonal pair should not be used as a high-confidence symmetry
benchmark until the midline tie is fixed and the pair is rerun. For agent-game
use, this is still useful information: the metric system detects that the two
nominally mirrored designs are not robustly equivalent.

## Recommended Fix

For strict mirror tests:

1. Avoid material interfaces and design-cell boundaries exactly on `y=25 nm`,
   or define an explicit crack-line tie rule that assigns mirrored midline
   centroids consistently.
2. Rerun the diagonal pair after the mapping fix.
3. Add a mirror-consistency diagnostic for benchmark designs:

$$P_{\mathrm{mirror}} = \frac{|S(D)-S(MD)|}{0.5[S(D)+S(MD)]}.$$

This should be reported as a robustness diagnostic, not necessarily included in
the single-design reward.

## Exact-Symmetry Retest Pair

An exact-symmetry retest pair has been added:

- `baselines/diagonal_crack_deflector_midline_symmetric.json`
- `baselines/diagonal_crack_deflector_midline_symmetric_mirror.json`

The key change is that design rows 4 and 5 are identical. Since the production
center-cell mesh places some element centroids exactly on `y=25 nm`, this makes
the element-level material map exactly symmetric under the upper/lower mirror
operation. A dry mesh check with `mesh_a = 10 A`, center topology, and
`grip_buffer_nm = 5` gives:

```text
designable elements compared: 20299
missing mirrored centroids: 0
angle-type mismatches: 0
```

Run the retest pair with:

```bash
cd archive://fem-source/test/fem_cst_patch/material_design_game
./run_open070_remaining_suite.sh exact_mirror
```

## Quad-Mapped 20 x 9 Retest Pair

A cleaner game-grid variant has also been added:

- `baselines/diagonal_crack_deflector_20x9_quad.json`
- `baselines/diagonal_crack_deflector_20x9_quad_mirror.json`

This pair uses `grid_nx = 20`, `grid_ny = 9`, and `54 / 180 = 30%` phase-2
cells. It is intended to be run with `--design-map-mode quad`, where each design
cell maps to exactly `5 x 5` FEM quads. The centered designable quad rows are
`8-52`, so the designable material-map region spans:

```text
y = 2.86885 to 47.13115 nm
```

The crack remains centered in the designable region. The central design row is
row 4, mapped to FEM quad rows `28-32`, and the crack row is quad row `30`.

A dry element-map check gives:

```text
designable elements compared: 17899
missing mirrored centroids: 0
angle-type mismatches: 0
```

Run this pair with:

```bash
cd archive://fem-source/test/fem_cst_patch/material_design_game
./run_open070_remaining_suite.sh quad20x9_diagonal
```

## Quad-Mapped 20 x 9 Result

The two quad-mapped runs completed without missing output files. Both used the
finalized open-0.70 protocol:

```text
A = 0.70 nm, d = 10 nm, x_start = -20 nm, x_end = 95 nm,
n_ramp = 1, n_surf = 60
```

| quantity | diagonal | mirror | relative difference |
|---|---:|---:|---:|
| score | 0.178010 | 0.177972 | 0.022% |
| final crack extension | 64.833 nm | 64.833 nm | 0.000% |
| peak reaction force | 2.201e6 nN | 2.170e6 nN | 1.45% |
| external work | 8.834e6 eV | 8.806e6 eV | 0.318% |
| G_balance | 17.362 kJ/m^2 | 17.407 kJ/m^2 | 0.259% |
| largest crack-front jump | 11.667 nm | 11.667 nm | 0.000% |
| main-crack y span | 20.000 nm | 20.000 nm | 0.000% |
| main-crack tortuosity | 1.1336 | 1.1273 | 0.556% |
| secondary crack components | 1 | 1 | same |

Both cases are classified as `partial_extension`, not as failed runs. The crack
front reaches `x ~= 89.83 nm`, corresponding to `64.83 nm` extension from the
initial `25 nm` crack tip, and then stalls before the nominal `70 nm` target
extension. This means the pair is suitable as a mirror-symmetry diagnostic, but
not yet a full-fracture benchmark under this loading amplitude.

The element-level fracture pattern is now close to mirror symmetric:

```text
deleted elements:
  diagonal = 354
  mirror   = 357

exact reflected missing elements:
  diagonal -> mirror = 14
  mirror -> diagonal = 17

nearest reflected deleted-element distance:
  mean = 0.021-0.028 nm
  median = 0 nm
  p90 = 0 nm
  max = 0.743-1.000 nm
```

For the reflected element matches, the deletion timing differs by at most two
accepted loading states for the checked pair. Most matched elements delete at the
same state:

```text
matched reflected elements: 340
timing differences: 286 at 0, 25 at -1, 23 at +1, 6 at -2
```

The deleted-element material types are also physically interpretable. In both
runs, all deleted elements are phase 1:

```text
diagonal:        type 1 = 354, type 2 = 0
diagonal mirror: type 1 = 357, type 2 = 0
```

Thus, the phase-2 diagonal band acts primarily as a stiff/strong deflector or
shield. The crack follows the weaker phase-1 corridor around it, downward in one
case and upward in the reflected case.

The old diagonal pair showed a large mirror inconsistency. The quad-mapped
`20 x 9` pair removes the mapping ambiguity and makes the observed differences
small enough to attribute to local irreversible fracture-path branching and final
small secondary damage, rather than to the design-to-FEM mapping itself.
