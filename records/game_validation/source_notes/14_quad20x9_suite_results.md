# Quad-Mapped 20 x 9 Suite Results

This note summarizes the first completed `20 x 9` quad-mapped material-design
suite under the selected open-0.70 surfing protocol.

## Run Status

All `16` suite cases produced `result.json`.

The two diagonal cases reused prior `20 x 9` quad-mapped runs. The remaining
cases were newly run. The modeling process is no longer running.

All cases now have a completed or explicitly classified result. The
`layered_laminate_20x9` entry uses the snap-through rescue run, which completed
the nominal loading protocol. It is classified as completed partial fracture
with validated snap-through and substantial off-path damage, not as an
algorithm-failure case.

## Main Results

The table is sorted by the current energy-balance score. `G_eff_75` is the
post-ramp energy balance normalized by the fixed effective propagation length
`75 nm`. The official table includes only the standard `A = 0.70 nm` protocol,
plus the `A = 0.70 nm` snap-through rescue for `layered_laminate_20x9`. The
exploratory `A = 0.80 nm` runs are excluded because the corresponding standard
runs do not satisfy the final second-round trigger.

| case | terminal | score_E | G_eff_75 [kJ/m2] | F_peak [10^6 nN] | ext [nm] | snap [nm] | edge frac | note |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `horizontal_band_20x9` | True | 0.411 | 24.67 | 4.09 | 74.83 | 8.00 | 0.052 | target_extension_reached |
| `crack_tip_arc_20x9` | True | 0.378 | 16.43 | 5.64 | 74.83 | 10.33 | 0.046 | target_extension_reached |
| `compact_cluster_20x9` | True | 0.376 | 16.06 | 4.89 | 74.83 | 8.00 | 0.051 | target_extension_reached |
| `diagonal_deflector_mirror_20x9` | False | 0.355 | 15.05 | 3.48 | 64.83 | 11.67 | 0.013 | load_bearing_partial |
| `diagonal_deflector_20x9` | False | 0.355 | 15.01 | 3.53 | 64.83 | 11.67 | 0.013 | load_bearing_partial |
| `staggered_brick_wall_20x9` | True | 0.346 | 14.29 | 3.96 | 74.83 | 14.33 | 0.039 | target_extension_reached |
| `lower_half_20x9` | True | 0.324 | 8.39 | 1.71 | 74.83 | 3.00 | 0.051 | target_extension_reached |
| `upper_half_20x9` | True | 0.324 | 8.51 | 1.75 | 74.83 | 4.00 | 0.052 | target_extension_reached |
| `random_seed_006_20x9` | True | 0.322 | 13.66 | 3.36 | 74.83 | 9.50 | 0.041 | target_extension_reached |
| `random_seed_001_20x9` | True | 0.315 | 12.19 | 2.74 | 74.83 | 7.67 | 0.043 | target_extension_reached |
| `random_seed_002_20x9` | True | 0.306 | 10.43 | 1.81 | 74.83 | 5.33 | 0.048 | target_extension_reached |
| `random_seed_005_20x9` | True | 0.306 | 11.36 | 2.17 | 74.83 | 8.00 | 0.050 | target_extension_reached |
| `random_seed_004_20x9` | True | 0.306 | 11.79 | 3.13 | 74.83 | 11.67 | 0.040 | target_extension_reached |
| `random_seed_003_20x9` | True | 0.302 | 10.35 | 2.77 | 74.83 | 10.33 | 0.051 | target_extension_reached |
| `vertical_barrier_20x9` | False | 0.226 | 20.00 | 4.50 | 9.83 | 3.33 | 0.128 | functional_fracture |
| `layered_laminate_20x9` | False | 0.221 | 16.60 | 4.38 | 19.83 | 2.33 | 0.100 | snap_rescue_functional_fracture |

The full CSV table is:

```text
quad20x9_suite_results.csv
```

## Figures

The Markdown previews below use PNG files. Matching PDF files are generated in
the same `figures/` folder and should be preferred for paper/SI assembly because
the text and line art remain vectorized.

**Figure 1. Energy-balance score over the suite.**
![Energy-balance score](figures/quad20x9_suite_score_energy_balance.png)

**Figure 2. Trial v3 score from the eight performance axes.** This is not yet
the final game reward. It is a consistency test in which the scalar score is
built from the same axes shown in Figure 9.
![Trial v3 score](figures/quad20x9_suite_score_v3_trial.png)

**Figure 3. Strength-toughness performance space.**
![Strength-toughness space](figures/quad20x9_suite_strength_toughness.png)

**Figure 4. Reaction-force histories for all suite cases.** Force is computed
from the average absolute top and bottom boundary reactions and converted from
`eV/Angstrom` to `nN`. The vertical dotted line marks the initial crack tip at
`x = 25 nm`.
![Reaction-force histories](figures/quad20x9_suite_force_histories.png)

**Figure 5. Nominal stress histories for all suite cases.** The plotted stress
is the recorded `stress_yy_3d_gpa` history from the fixed surfing-boundary
protocol. The vertical dotted line marks the initial crack tip at `x = 25 nm`.
![Stress histories](figures/quad20x9_suite_stress_histories.png)

**Figure 6. Overlaid force and stress histories.** All suite cases are plotted
together for direct comparison. Line colors follow the trial-v3 score ranking,
and thicker lines mark the current top six designs.
![Overlaid force and stress histories](figures/quad20x9_suite_force_stress_overlay.png)

**Figure 7. Crack paths for all suite cases.** The background shows the
quad-mapped material layout. Blue-gray is phase 1, red is phase 2, and the black
line is the initial precrack. The overlaid points are centroids of deleted
FEM elements, including design-region and supporting-boundary elements, colored
by accepted loading index.
![Crack paths](figures/quad20x9_suite_crack_paths.png)

**Figure 8. Fracture diagnostics.**
![Fracture diagnostics](figures/quad20x9_suite_fracture_diagnostics.png)

**Figure 9. Eight-axis engineering performance polygons.** Each polygon
summarizes one design using the same normalized axes used by the trial v3 score:
effective fracture energy, actual crack length, remaining ligament, strength,
manufacturing simplicity, stable growth, no-snap preference, and model
reliability. Larger values are favorable for each axis, but larger polygon area
is not automatically a better design because the axes represent different
engineering tradeoffs.
![Engineering performance polygons](figures/quad20x9_suite_performance_polygons.png)

## Engineering Performance View

The scalar score is useful for agent feedback, but it is not enough for
scientific interpretation. For design evaluation we separate the measured
response into engineering axes:

| axis | metric used here | physical meaning | caution |
|---|---|---|---|
| effective fracture energy | suite-normalized `G_eff_75` | post-ramp fracture work normalized by the `75 nm` effective propagation length | for partial fracture this is a protocol-level energy measure, not a completed Griffith fracture energy |
| actual crack length | suite-normalized `crack_surface_length_nm` | rewards creation of longer/tortuous fracture surface | can be inflated by support or edge damage, so it must be read with model reliability |
| remaining ligament | `1 - extension_nm / 75` | crack-arrest reserve after the fixed protocol | high value is favorable only if residual load is meaningful and the algorithm completed cleanly |
| strength | suite-normalized `F_peak` | maximum reaction force during the fixed surfing protocol | high force can come from useful reinforcement or from undesirable load transfer into edges |
| manufacturing simplicity | inverse of interface complexity and phase-2 cluster count | lower interface length and fewer isolated clusters are preferred | this is a manufacturability proxy, not a physics law |
| stable crack growth | suite-normalized crack-growth event count | rewards distributed propagation over many accepted loading states | should be interpreted with crack path and snap metrics |
| no snap | inverse normalized `largest_snap_nm` | penalizes one dominant brittle jump | snap-through can be physical, so this is a soft preference |
| model reliability | designable crack-surface fraction times edge/off-path control | prefers cracks inside the designable material region | used as a reliability gate for the trial score |

The polygon axes are diagnostic coordinates. The trial v3 scalar score is built
from the same axes so the ranking can be interpreted directly from Figure 9:

```text
S_v3 = R_model *
       (0.28 S_G + 0.16 S_L + 0.14 S_R + 0.18 S_F
        + 0.10 S_M + 0.08 S_Q + 0.06 S_N)
```

Here `S_G` is effective fracture energy, `S_L` is actual crack length, `S_R` is
remaining ligament, `S_F` is strength, `S_M` is manufacturing simplicity, `S_Q`
is stable crack growth, and `S_N` is the no-snap term. `R_model` is the model
reliability factor. It multiplies the physical score because support/boundary
fracture should reduce confidence in the material-design ranking rather than
act as just another small additive penalty.

The full trial score table is:

```text
quad20x9_suite_trial_score_v3.csv
```

The resulting trial ranking is:

| rank | case | `S_v3` | physical score | model reliab. |
|---:|---|---:|---:|---:|
| 1 | `horizontal_band_20x9` | 0.629 | 0.645 | 0.974 |
| 2 | `crack_tip_arc_20x9` | 0.608 | 0.623 | 0.977 |
| 3 | `compact_cluster_20x9` | 0.588 | 0.604 | 0.974 |
| 4 | `staggered_brick_wall_20x9` | 0.523 | 0.534 | 0.981 |
| 5 | `diagonal_deflector_mirror_20x9` | 0.494 | 0.579 | 0.853 |
| 6 | `diagonal_deflector_20x9` | 0.490 | 0.575 | 0.853 |
| 7 | `random_seed_006_20x9` | 0.464 | 0.474 | 0.980 |
| 8 | `random_seed_004_20x9` | 0.448 | 0.457 | 0.980 |
| 9 | `random_seed_001_20x9` | 0.441 | 0.451 | 0.978 |
| 10 | `lower_half_20x9` | 0.440 | 0.451 | 0.974 |
| 11 | `upper_half_20x9` | 0.426 | 0.438 | 0.974 |
| 12 | `random_seed_002_20x9` | 0.412 | 0.423 | 0.976 |
| 13 | `random_seed_003_20x9` | 0.400 | 0.411 | 0.975 |
| 14 | `random_seed_005_20x9` | 0.389 | 0.400 | 0.975 |
| 15 | `layered_laminate_20x9` | 0.343 | 0.737 | 0.466 |
| 16 | `vertical_barrier_20x9` | 0.254 | 0.807 | 0.315 |

This ranking is useful as a first test: the vertical barrier and layered
laminate have high physical-score components, but their model-reliability gates
are low because large portions of the crack surface move outside the designable
region. They therefore no longer dominate the trial score simply by creating a
large amount of boundary/support damage.

This view supports a more careful game objective: find designs that are both
strong and tough while avoiding excessive interface complexity and uncontrolled
damage. The point is not to collapse all mechanics into one number. The point is
to give the agent and the human reviewer enough structure to understand why a
design performs well.

Under this view, the main cases separate into different engineering classes:

- `horizontal_band_20x9` gives the highest measured energy absorption and clean
  terminal fracture. It is a strong toughness benchmark, but it is also a
  direct crack-corridor reinforcement strategy rather than a subtle toughening
  architecture.
- `crack_tip_arc_20x9` and `compact_cluster_20x9` combine high peak strength
  with clean terminal fracture. These are better examples of crack-tip
  shielding strategies.
- `diagonal_deflector_20x9` and `diagonal_deflector_mirror_20x9` show useful
  crack-arrest reserve and low edge damage. Their residual force remains above
  the lower descriptive threshold, so they are classified as load-bearing
  near-terminal partial fractures. They do not satisfy the stricter second-round
  trigger because `F_final / F_peak < 0.20` and the connected crack already
  reaches `0.926` of the target length. Their exploratory `A = 0.80 nm` runs
  are therefore excluded from official scoring.
- `vertical_barrier_20x9` has high force and high apparent arrest reserve, but
  its final residual force is small under the standard protocol
  (`F_final / F_peak = 0.0115`). It is therefore classified as functional
  fracture rather than true load-bearing crack arrest. The edge/off-path damage
  remains physically important: the barrier redirects failure into bypass
  routes instead of carrying sustained load.
- `staggered_brick_wall_20x9` reaches terminal fracture and performs above the
  random ensemble, but the large snap indicates intermittent arrest followed by
  unstable release. This behavior may be physically meaningful for brittle
  layered/brick architectures, so it should be reported explicitly.
- `layered_laminate_20x9` is no longer an algorithm-incomplete case after the
  snap-through rescue run. It is classified as functional fracture
  (`F_final / F_peak = 0.0320`) with validated snap-through and substantial
  off-path damage, not as a clean crack-arrest design.

## Interpretation

The suite is informative: the metrics distinguish several physically different
classes.

1. `horizontal_band_20x9` is the strongest current performer by the
   energy-balance score. It reaches terminal extension and has the largest
   `G_eff_75`. This is physically plausible because phase 2 is placed directly
   in the crack corridor, forcing the crack to consume stronger material.

2. `crack_tip_arc_20x9` and `compact_cluster_20x9` are the next best clean
   terminal cases. Both concentrate reinforcement near the crack-tip region and
   show high peak force. This supports the idea that local crack-tip shielding
   is useful in this protocol.

3. The diagonal pair remains nearly symmetric and moderately strong, but both
   are partial-extension cases. Their results are useful as symmetry checks and
   as examples of deflection/shielding, but they should not be treated as clean
   full-fracture rankings without further driving or separate interpretation.

4. `staggered_brick_wall_20x9` reaches terminal extension and performs above the
   random ensemble mean, but not as strongly as expected. It has the largest
   crack jump among clean terminal cases. This suggests that the current
   platelet geometry may create intermittent arrest and snap-through rather than
   smooth distributed toughening.

5. The upper/lower mirror pair is consistent. Both reach terminal extension and
   have similar force and energy values. This is a good numerical symmetry check.

6. The random ensemble gives a useful baseline band. The structured
   `horizontal_band`, `crack_tip_arc`, `compact_cluster`, and `staggered_brick`
   cases all score above the random cases by `score_E`, except that the diagonal
   cases are partial and need special treatment.

7. `vertical_barrier_20x9` stores substantial energy and has high peak force,
   but it does not drive the main crack through the strip. It also has the
   highest edge/off-path damage among this suite. This is physically meaningful:
   a continuous barrier can be strong but can redirect damage into undesirable
   paths rather than produce controlled through-fracture. The residual-force
   policy classifies this standard run as functional fracture because the final
   reaction force is only `1.15%` of the peak.

8. `layered_laminate_20x9` completed after applying the explicit snap-through
   rescue rule. It is physically informative but not clean: the protocol
   completed, the main crack remained partial, and off-path damage became
   substantial. The final reaction force is only `3.20%` of the peak, so this
   is also functional fracture rather than load-bearing arrest. This makes it a
   useful example of laminate-induced instability rather than a simple
   high-toughness design.

## Immediate Conclusions

The updated `20 x 9` quad mapping improves design clarity and produces a useful
performance spread. The current scoring can distinguish:

- direct crack-path reinforcement,
- tip shielding,
- random mixtures,
- mirror controls,
- partial/arrested barriers,
- numerically difficult laminate behavior.

For the material-design game, the trial v3 score is now the more transparent
candidate reward because its eight components are visible in the polygon plot.
`score_energy_balance_v2` remains useful as the previous reference score.

## Outcome Policy Learned From The Four Partial Cases

The four important partial-response cases are:

```text
vertical_barrier_20x9
diagonal_deflector_20x9
diagonal_deflector_mirror_20x9
layered_laminate_20x9
```

They show that `terminal_fracture_reached = false` is not sufficient by itself
to decide whether a design is weak, tough, functionally fractured, or
algorithmically difficult. We therefore separate four concepts:

| concept | definition | scoring implication |
|---|---|---|
| connected terminal fracture | the connected main crack reaches the forward target or spans almost the full height | standard completed-fracture scoring |
| functional fracture | projected crack/damage nearly covers the ligament and final reaction force is small | treat as mechanically failed even if graph connectivity is not terminal |
| load-bearing partial fracture | terminal criterion is false and final reaction force remains significant | mechanically meaningful residual ligament; reserve loading only if stricter eligibility is met |
| validated snap-through | repeated bisection gives the same force-converged damage jump | accept as physical instability and report the snap explicitly |

For future game episodes, second-round loading should not be triggered just
because the connected crack is non-terminal. It should be triggered only when
the remaining ligaments still carry load:

```text
Round-2 eligible if:
  algorithm completed or validated snap-through completed
  terminal_fracture_reached == false
  functional_fracture == false
  F_final / F_peak >= 0.20
  connected_extension_nm / target_extension_nm <= 0.85
```

The lower `0.10` residual-force threshold is still useful for identifying
load-bearing partial fracture. The higher `0.20` threshold is used only for
triggering a second run. The extension cutoff avoids spending a second run on
near-terminal partial cracks where only a small ligament remains and the second
run is unlikely to change the physical interpretation.

This rule avoids unfairly penalizing crack-arresting designs while also avoiding
unnecessary second runs for samples that are already mechanically failed or
already nearly fractured.

Applying the policy to the four partial-response cases gives:

| case | F_final / F_peak | connected extension / target | projected crack-surface coverage | outcome class | round-2 eligible |
|---|---:|---:|---:|---|---:|
| `vertical_barrier_20x9` | 0.0115 | 0.140 | 1.000 | functional fracture | no |
| `diagonal_deflector_20x9` | 0.1510 | 0.926 | 1.013 | load-bearing near-terminal partial fracture | no |
| `diagonal_deflector_mirror_20x9` | 0.1475 | 0.926 | 1.013 | load-bearing near-terminal partial fracture | no |
| `layered_laminate_20x9` snap rescue | 0.0320 | 0.283 | 1.000 | functional fracture with validated snap-through | no |

Under the final policy, none of these four cases triggers an official
second-round run. The benchmark results in this document therefore remain a
single-round comparison, except for the `A = 0.70 nm` snap-through rescue used
to complete the layered-laminate case.

## Next Checks

1. Inspect OVITO for the top candidates:
   `horizontal_band_20x9`, `crack_tip_arc_20x9`, and
   `compact_cluster_20x9`.
2. Inspect `vertical_barrier_20x9` to separate physical edge-bypass behavior
   from undesirable support artifacts.
3. Inspect the snap-rescued `layered_laminate_20x9` in OVITO to understand the
   off-path damage and validated instability.

## Rescue Rule For Unstable Snap-Through

The `layered_laminate_20x9` case shows a useful limitation of the first adaptive
acceptance rule. The minimizer reached force tolerance, but the adaptive driver
kept rejecting the next state because the number of newly broken elements stayed
above the large-damage cap even after repeated bisection:

```text
broken_delta ~= 105
adaptive_max_broken_delta = 100
minimum tested load increment ~= 1e-5 A
```

This is consistent with a real brittle snap-through event: once the stability
limit is crossed, the next equilibrium contains a finite crack jump that cannot
be made arbitrarily small by reducing the loading increment.

The adaptive backend now supports an explicit rescue rule. If a candidate is
force-converged and repeated bisection does not reduce the large damage event,
it can be accepted as:

```text
accepted_unstable_snap_through
```

This does not change the loading protocol. It only changes the acceptance policy
for physically coherent unstable events. The first rescue target is:

```bash
cd archive://fem-source/test/fem_cst_patch/material_design_game
./run_quad20x9_rescue_unfinished.sh
```

The rescue episode is:

```text
bench_open070_d10_xm20_r1s60_quad20x9_layered_laminate_snap_rescue
```

## Layered Laminate Rescue Outcome

The rescue run completed the full nominal surfing schedule:

```text
episode: bench_open070_d10_xm20_r1s60_quad20x9_layered_laminate_snap_rescue
accepted adaptive states: 74 / 74 targets
failed_reason: None
accepted unstable snap-through events: 1
```

The accepted snap-through event occurred at the same point where the original
run stalled. The driver repeatedly bisected the load increment, but the damage
jump stayed nearly unchanged:

```text
previous surf center: 33.1875 nm
accepted snap center: 33.1894 nm
accepted increment: 0.00187 nm
broken_delta: 105 elements
max_force: 2.85e-6
acceptance label: accepted_unstable_snap_through
```

This supports the interpretation that the stalled event was a physical unstable
damage transition, not an ordinary minimization failure.

The completed rescue trajectory is still a partial-fracture case:

| metric | original stalled run | snap-rescue run |
|---|---:|---:|
| completed loading protocol | no | yes |
| forward crack extension [nm] | 19.83 | 19.83 |
| damage-front extension [nm] | 24.50 | 56.50 |
| `G_eff_75` [kJ/m2] | 7.82 | 16.60 |
| peak force [10^6 nN] | 4.38 | 4.38 |
| designable deleted elements | 182 | 239 |
| edge deleted fraction | 0.022 | 0.100 |
| off-path deleted fraction | 0.000 | 0.209 |
| largest snap [nm] | 2.33 | 2.33 |

The important conclusion is that the laminate no longer belongs in the
"algorithm did not finish" category after rescue. It belongs in a different
category: **algorithm completed, partial fracture with substantial off-path
damage after a validated snap-through event**.

For scoring, this should not be treated as a clean high-toughness arrest case.
The energy absorption is meaningful, but the high off-path damage means the
architecture is redirecting damage broadly rather than producing controlled
crack advance along the intended ligament. This is physically useful feedback
for the material-design game: layered architectures can create strong unstable
transitions, but the current laminate pattern does not yet give clean,
controlled fracture resistance.

## Exploratory A = 0.80 Runs Excluded From The Current Policy Results

Before the stricter round-2 trigger was finalized, three `A = 0.80 nm` tests
were run for `vertical_barrier_20x9`, `diagonal_deflector_20x9`, and
`diagonal_deflector_mirror_20x9`. These runs are useful for policy development,
but they are not included as official second-round score inputs because none of
the corresponding standard `A = 0.70 nm` cases satisfy the final trigger rule.

The exploratory results showed:

- `vertical_barrier_20x9` undergoes validated snap-through at `A = 0.80 nm` and
  then carries essentially no residual load (`F_final / F_peak = 5.81e-11`).
  This confirms functional fracture, not load-bearing reserve.
- `diagonal_deflector_20x9` and `diagonal_deflector_mirror_20x9` remain
  consistent and clean at `A = 0.80 nm`, but their connected crack extension is
  already `0.926` of the target length in the standard run. The second run does
  not materially change the crack path or physical interpretation.

The final policy therefore keeps the official benchmark single-round for this
suite. A second round is reserved for future designs that retain stronger and
more substantial load-bearing ligaments after the standard test.
