# Finalized Game Protocol And Metrics

This note freezes the current material-design game protocol and defines how to
read the modeling outputs. The goal is a stable, physics-rich ranking surrogate,
not a calibrated fracture-toughness experiment.

## Loading Protocol

Use the following fixed protocol for the first full material-design game suite:

```text
mesh_a = 10 A
mesh_topology = center-cell
phase_library = phase_library_bio_moderate.json
surf_open_max_nm = 0.70
surf_d_nm = 10
surf_center_start_nm = -20
surf_center_end_nm = 95
n_ramp_steps = 1
n_surf_steps = 60
minimizer = cg
```

The surfing-boundary opening is applied through prescribed vertical
displacements on the upper and lower loading bands. For load state `s`,

```text
g(x,s) = A(s) / (1 + exp((x - x_c(s))/d))
u_y_top(x,s) = +g(x,s)
u_y_bottom(x,s) = -g(x,s)
total opening = 2 g(x,s)
```

The initial ramp state uses `x_c = -20 nm` and reaches `A = 0.70 nm`. The
subsequent surfing stage keeps `A` fixed and moves `x_c` from `-20 nm` to
`95 nm` in `60` quasi-static increments. After every load update, the interior
nodes are minimized before accepting the state.

This protocol was selected because it:

- fully fractures the homogeneous phase-1 and phase-2 endpoints,
- fully fractures the vertical-barrier and staggered-brick gate cases,
- keeps both homogeneous crack paths essentially straight,
- gives good pure-phase agreement with element-deletion theory,
- is less violent than the `A = 0.75 nm` protocol,
- gives better phase-2 energy-balance agreement than the tested `d = 12 nm`
  protocol.

## Pure-Phase Benchmark

For pure homogeneous phases only, compare the measured fracture energy against
the element-deletion theory using a fixed theoretical mesh width:

```text
h_eff = sqrt(2)/2 * a
```

For the current `a = 1 nm` mesh:

```text
h_eff = 0.7071 nm
t = 1.0 nm
G_delete = G0_2d * h_eff / t
G0_2d = sigma_2d,c^2 / (2 E_2d)
```

The selected-protocol pure-phase benchmark is:

| phase | theory `G_delete` (J/m2) | measured `G_balance` (J/m2) | measured/theory |
| --- | ---: | ---: | ---: |
| phase 1 | 7080.7 | 7427.7 | 1.049 |
| phase 2 | 25490.5 | 24034.0 | 0.943 |

This is the current validation basis for the backend. The fixed `h_eff` is not
used to judge mixed designs; it is only a clean pure-material theory reference.

## Energy Balance For Modeling Results

Use the accepted ramp-end state as the start of the fracture measurement.

```text
state 0 = accepted state after the initial ramp
state 1 = final or terminal fractured state
```

The primary measured fracture energy is:

```text
G_balance = ((W1 - W0) + U0 - U1) / (t * L_add)
```

where:

```text
W0 = cumulative boundary work at ramp end
W1 = cumulative boundary work at final fracture
U0 = element strain energy at ramp end
U1 = element strain energy at final fracture
L_add = crack extension after ramp
t = sheet thickness
```

The numerator is the fracture-stage boundary work plus the strain energy
released from the ramped state, minus the strain energy still stored after
fracture. It excludes the work needed to build the ramped initial state.

For mixed designs, interpret `G_balance` as the effective energy consumed by the
full fracture process under the fixed game protocol. It includes fracture
through either phase, interface-following cracks, crack deflection, branching,
bridging/ligament failure, and collateral damage.

For game scoring and monitoring, also report a fixed-length normalization:

```text
G_balance_effective = ((W1 - W0) + U0 - U1) / (t * L_eff)
L_eff = W_strip - a0 = 100 nm - 25 nm = 75 nm
```

This avoids rewarding a design only because the crack-front detector reports a
short projected extension. If a sample consumes a large amount of energy but
does not fracture across the effective `75 nm` ligament, the fixed-length value
keeps the comparison conservative.

Also report the energy per deleted element:

```text
E_deleted = ((W1 - W0) + U0 - U1) / N_deleted
```

Use this only as a diagnostic. It helps identify whether a design consumes
energy by distributed fracture/damage or by a small number of high-energy
deleted elements. It is not an intrinsic material property.

## Reported Mixed-Design Metrics

For mixed designs, do not compare to one local deletion-theory value. Compare
against the pure-phase baselines and rule-of-mixtures expectations. Report:

```text
G_projected = consumed energy / (t * projected crack extension)
G_effective = consumed energy / (t * 75 nm)
G_surface   = consumed energy / (t * estimated created crack length)
E_deleted   = consumed energy / total deleted design-region elements
peak reaction force
nominal peak stress
work to target extension
work to terminal fracture
largest crack jump
crack tortuosity
edge deletion fraction
terminal fracture reached
failure mode
```

For scoring, `G_projected` is the preferred toughness metric because it rewards
useful toughening mechanisms such as deflection, bridging, and tortuous crack
growth. For expert diagnosis, also report `G_surface`, crack-path maps, and
failure-mode descriptors so we can separate intrinsic resistance from longer
crack paths or edge-dominated failure.

## Current Rule

- Pure phases validate the backend mechanics with fixed-`h_eff`
  element-deletion theory.
- Mixed designs are ranked by measured response under the fixed protocol.
- All designs must use the same mesh, phase library, loading protocol,
  minimization settings, and postprocess definitions during one game study.
