# Open070 Four-Case Metric Evaluation

This note evaluates the first four completed cases under the finalized game
protocol:

```text
A = 0.70 nm
d = 10 nm
x_start = -20 nm
x_end = 95 nm
n_ramp = 1
n_surf = 60
mesh_a = 10 A
```

The goal is to test whether the selected measurements distinguish physically
meaningful design performance in toughness, strength, fracture quality, and
material-distribution complexity.

Machine-readable metrics are stored in:

```text
key_results/open070_four_case_metrics.csv
```

## Primary Measurements

For fracture energy, use the ramp-excluded balance:

$$G_{\mathrm{balance}} = \frac{(W_1-W_0)+U_0-U_1}{tL_{\mathrm{add}}}.$$

where state `0` is the accepted ramp-end state and state `1` is the final or
terminal fractured state. This excludes the work needed to build the initial
ramped state and measures the energy consumed during the fracture-driving
stage.

For strength, use boundary reaction force metrics rather than global pressure.
The surfing boundary is localized, so global box stress is not the most
reliable strength measure. The paired reaction force is

$$F_{\mathrm{pair}} = \frac{|F_{\mathrm{top}}|+|F_{\mathrm{bottom}}|}{2}.$$

Recommended strength descriptors:

$$F_{\mathrm{onset}} = F_{\mathrm{pair}}\ \text{at first crack advance}.$$

$$F_{\mathrm{peak}} = \mathrm{maximum}\ F_{\mathrm{pair}}\ \text{before terminal fracture}.$$

$$F_{70} = F_{\mathrm{pair}}\ \text{when projected crack extension reaches 70 nm}.$$

$$F_{\mathrm{final}} = F_{\mathrm{pair}}\ \text{at the final accepted state}.$$

`F_onset` measures resistance to first damage. `F_peak` measures maximum load
capacity, but can be inflated by unstable catastrophic barriers. `F_70` and
`F_final` measure residual load carrying during and after crack propagation.

For material-distribution complexity, use physical interface length:

$$L_{\Gamma} = N_{\mathrm{vertical}}\Delta y_{\mathrm{cell}} + N_{\mathrm{horizontal}}\Delta x_{\mathrm{cell}}.$$

$$P_{\Gamma} = \frac{L_{\Gamma}}{L_{\Gamma,\max}}.$$

For the current `20 x 10` grid on a `100 x 50 nm` strip, `cell_dx = cell_dy =
5 nm`, so `L_interface = 5 nm * interface_count`. The maximum possible grid
interface length is `1850 nm`.

## History Plots

**Figure 1. Crack, force, and energy histories.** The histories show that all
four cases reach terminal fracture, but the path to fracture differs strongly.
The vertical barrier stores and releases much more energy, while the staggered
brick produces a more distributed crack path.

![Open070 four-case histories](figures/open070_four_case_histories.png)

**Figure 2. Metric comparison.** `G_balance`, peak force, and interface length
measure different aspects of performance. A design should not be judged by one
number alone.

![Open070 four-case metric bars](figures/open070_four_case_metric_bars.png)

## Metric Table

| case | terminal | `G_balance` [J/m2] | `G_balance / phase1` | `F_peak / phase1 peak` | `F_onset / phase1 peak` | largest snap [nm] | tortuosity | edge deleted frac | interface length [nm] | interface penalty |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| phase 1 | yes | 7428 | 1.00 | 1.00 | 0.75 | 4.0 | 1.00 | 0.054 | 0 | 0.000 |
| phase 2 | yes | 24034 | 3.24 | 3.46 | 2.54 | 6.0 | 1.00 | 0.051 | 0 | 0.000 |
| vertical barrier | yes | 76114 | 10.25 | 18.32 | 1.15 | 45.3 | 1.36 | 0.359 | 100 | 0.054 |
| staggered brick | yes | 18661 | 2.51 | 2.33 | 1.56 | 9.0 | 1.41 | 0.032 | 330 | 0.178 |

## Physical Interpretation

### Homogeneous Endpoints

The two pure phases behave as required for benchmark controls.

- Phase 1 is the weak, low-energy matrix endpoint.
- Phase 2 is the strong/stiff endpoint.
- Both cracks remain straight with tortuosity `1.0`.
- Phase 2 raises `G_balance` by `3.24x`, close to the theoretical
  `sigma_c^2/E` ratio of `3.6`.
- Phase 2 raises peak force by `3.46x`.

This confirms that the backend can distinguish the two materials in both
toughness-like and strength-like measurements.

### Vertical Barrier

The vertical barrier is a high-resistance but poor-quality failure mode.

Positive signals:

- `G_balance / phase1 = 10.25`, the largest of the four cases.
- `F_peak / phase1 peak = 18.32`, also the largest.
- The interface penalty is low, because the architecture is simple:
  `P_interface = 0.054`.

Negative signals:

- The largest crack jump is `45.3 nm`.
- The crack path spans essentially the whole sample height:
  `y_span = 49.84 nm`.
- Edge deletion fraction is high: `0.359`.
- The high peak force occurs late, after the barrier has stored a large amount
  of elastic energy. This is closer to catastrophic barrier failure than stable
  toughening.

Interpretation: the vertical barrier is strong and energy absorbing in the
projected-work sense, but it is not a clean stable crack-growth design. A score
that only rewards work or peak force would overvalue it. It needs instability
and edge-failure penalties.

### Staggered Brick

The staggered brick is a more physically interpretable toughening design.

Positive signals:

- It reaches terminal fracture under the same loading protocol.
- `G_balance / phase1 = 2.51`, a clear toughness gain.
- `F_peak / phase1 peak = 2.33`, a clear strength gain.
- It has the highest tortuosity among the four cases: `1.41`.
- Edge deletion is low: `0.032`.
- Largest snap is moderate: `9.0 nm`.

Cost:

- It has a larger interface length: `330 nm`, giving
  `P_interface = 0.178`.

Interpretation: the staggered brick does not maximize one metric, but it gives
a balanced strong-and-tough response with low edge artifacts. This is the type
of design the game should help agents discover and improve: not merely high
stored energy, but controlled crack redirection, distributed damage, and
retained load capacity.

## What The Metrics Distinguish

The selected metrics distinguish four physically different behaviors:

| behavior | metric signal |
| --- | --- |
| weak clean fracture | low `G_balance`, low force, low snap, straight path |
| strong homogeneous fracture | high `G_balance`, high force, straight path |
| catastrophic barrier | very high `G_balance` and `F_peak`, but large snap and high edge deletion |
| distributed toughening | moderate-high `G_balance`, moderate-high force, high tortuosity, low edge deletion |

This is the right structure for a design game. The agent should see a
multi-objective landscape, not a single monotonic reward. Strong designs can be
brittle. Tough designs can be complex. Interfaces can be useful or wasteful.

## Scoring Implications

A useful score should reward strength and toughness while exposing the tradeoff.
The score should not hide the raw metrics. Recommended structure:

$$S = w_T S_T + w_S S_S + w_R S_R - w_I P_{\Gamma} - w_E P_{\mathrm{edge}} - w_J P_{\mathrm{jump}}.$$

Recommended first-pass definitions:

$$S_T = \mathrm{min}\left(\frac{\log(G_{\mathrm{balance}}/G_{\mathrm{phase1}})}{\log(10)}, 1\right).$$

$$S_S = 0.6\,\mathrm{min}\left(\frac{F_{\mathrm{onset}}/F_{\mathrm{phase1,peak}}}{3}, 1\right) + 0.4\,\mathrm{min}\left(\frac{F_{\mathrm{peak}}/F_{\mathrm{phase1,peak}}}{5}, 1\right).$$

$$S_R = \mathrm{min}\left(\frac{F_{70}}{F_{\mathrm{phase1,peak}}}, 1\right).$$

$$P_{\mathrm{edge}} = f_{\mathrm{edge}}, \qquad P_{\mathrm{jump}} = \frac{\Delta a_{\mathrm{max}}}{\Delta a_{\mathrm{final}}}.$$

For strength:

$$S_S = 0.6S_{\mathrm{onset}} + 0.4S_{\mathrm{peak}}.$$

This prevents designs from being rewarded only for a late catastrophic peak.
For the vertical barrier, `F_peak` is enormous, but `F_onset` is only slightly
above phase 1 and the instability/edge penalties are severe. For the staggered
brick, both onset and peak improve while failure remains cleaner.

For a concrete first-pass comparison, use:

$$S = 0.35S_T + 0.25S_S + 0.15S_R - 0.10P_{\Gamma} - 0.25P_{\mathrm{edge}} - 0.25P_{\mathrm{jump}}.$$

This score is not final. It is a diagnostic score designed to test whether the
metric set separates physically different designs.

| case | toughness `S_T` | strength `S_S` | residual `S_R` | benefit | interface penalty | edge penalty | jump penalty | total penalty | diagnostic score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| phase 1 | 0.000 | 0.229 | 0.291 | 0.101 | 0.000 | 0.054 | 0.053 | 0.027 | 0.074 |
| phase 2 | 0.510 | 0.785 | 0.930 | 0.514 | 0.000 | 0.051 | 0.080 | 0.033 | 0.481 |
| vertical barrier | 1.000 | 0.630 | 0.419 | 0.570 | 0.054 | 0.359 | 0.606 | 0.246 | 0.324 |
| staggered brick | 0.400 | 0.499 | 0.871 | 0.396 | 0.178 | 0.032 | 0.120 | 0.056 | 0.340 |

This table shows why the metric design is useful:

- By raw benefit alone, vertical barrier is the strongest of the four because it
  stores very large elastic energy before failing.
- After edge and jump penalties, staggered brick slightly outranks vertical
  barrier among the mixed designs.
- Phase 2 remains the clean strong homogeneous upper reference.
- Phase 1 remains the weak baseline.

Thus the score distinguishes **high but brittle/catastrophic resistance** from
**balanced stable toughening**. That distinction is essential for the material
design game.

For the interface penalty, use a moderate weight. The staggered brick has a
larger interface length because its architecture is mechanically meaningful.
The penalty should discourage noisy scattering, not eliminate useful
bio-inspired complexity. A reasonable initial range is:

```text
w_I = 0.10 to 0.20
```

## Design-Discovery Principle

The metrics should help a designer discover genuinely better architectures, not
just optimize a surrogate artifact. Therefore:

- Always report raw toughness, strength, crack path, and interface metrics.
- Use normalized scores only as a compact game signal.
- Penalize failure modes that are hard to interpret physically, especially
  edge-dominated fracture and very large unstable jumps.
- Preserve multi-objective feedback so agents can reason about why a design
  succeeded or failed.

The current four cases support this approach. The vertical barrier and
staggered brick would be hard to compare with one scalar metric, but their
physical differences are clear when `G_balance`, strength, instability, crack
path, and interface length are reported together.
