# Homogeneous Material Benchmark

This note documents the mechanics estimate and simulation benchmark for the two homogeneous endpoint materials used in the first material-design game.

The goal is not to claim calibrated physical fracture toughness. The goal is to verify that the current FEM/CST fracture backend gives a coherent, mechanics-based ranking between the two material phases before using mixtures in the game.

## Material Library

Current target library: `phase_library_bio_moderate.json`

Effective sheet thickness used by the game backend:

```text
t = 10 A = 1 nm
```

| phase | role | E [GPa] | nu | strength [GPa] | strength/E |
|---|---|---:|---:|---:|---:|
| 1 | collagen-like matrix | 5 | 0.35 | 0.25 | 0.05 |
| 2 | mineralized reinforcement | 50 | 0.28 | 1.5 | 0.03 |

LAMMPS `angle_style fem/cst` receives 2D membrane coefficients:

```text
E_2d        = E_3d[GPa] * 1e4 * t[A]
strength_2d = strength_3d[GPa] * 1e4 * t[A]
```

For the current library:

| phase | E_2d | strength_2d |
|---|---:|---:|
| 1 | 500000 | 25000 |
| 2 | 5000000 | 150000 |

## Fracture Rule

The current FEM fracture rule is principal-stress based. Each element computes a plane-stress CST response. Damage is driven by

\[
\phi = \max(0, \sigma_1/\sigma_c)
\]

and the element is deleted when

\[
\phi \ge 1.
\]

Before deletion, the stress scale is reduced by

\[
s = 1 - \phi^4.
\]

Thus, the model has no independent Griffith surface-energy parameter. The effective fracture energy emerges from the elastic energy stored before stress-driven element deletion. It is therefore mesh and protocol dependent.

## Mechanics Estimate

The elastic energy density at tensile failure is estimated as

\[
u_c \approx \frac{\sigma_c^2}{2E}.
\]

This has units of volume energy density:

\[
u_c: \mathrm{J/m^3}.
\]

To estimate a physical surface energy or energy release rate, one must multiply by a process-zone width:

\[
G_{\mathrm{phys}} \sim u_c h_{\mathrm{eff}}.
\]

This gives units

\[
\mathrm{J/m^3}\cdot\mathrm{m}=\mathrm{J/m^2}.
\]

For the present game backend, the raw terminal work proxy

$$G_{\mathrm{work}} = \frac{W_{\mathrm{ext}}}{t \Delta a}$$

is useful for scoring because it measures how much work the imposed loading had
to do. It is not the best direct comparison to the element-deletion theory,
because it includes both dissipated fracture work and elastic energy that
remains stored in the two separated pieces after fracture.

For the homogeneous benchmark, the cleaner measured fracture-energy estimate is
the ramp-excluded energy balance:

$$G_{\mathrm{balance}} =
\frac{(W_1-W_0)+U_0-U_1}{t(a_1-a_0)}.$$

Here `0` means the accepted state at the end of the initial ramp, and `1` means
the final fractured state:

```text
W0 = cumulative boundary work at end of ramp
W1 = cumulative boundary work after full fracture
U0 = element strain energy at end of ramp
U1 = element strain energy after full fracture
a0 = crack extension at end of ramp
a1 = crack extension after full fracture
```

This definition excludes the work needed to build the ramped initial state, but
keeps the stored strain energy already present at that state. For a quasi-static
fracture process, this is the quantity that should approach the backend
element-deletion energy.

For direct comparison with the game backend, the more relevant theoretical estimate uses the same 2D membrane coefficients passed to `angle_style fem/cst`:

$$G_{0,\mathrm{2d}} \approx \frac{\sigma_{\mathrm{2d},c}^{2}}{2E_{\mathrm{2d}}}.$$

This quantity has the same internal energy-per-area dimension as the measured
work and energy-balance proxies. The conversion used for reporting is

\[
1\ \mathrm{eV}/\mathrm{A}^{2}=16.02176634\ \mathrm{J}/\mathrm{m}^{2}.
\]

Using the current membrane coefficients gives:

| phase | \(G_{0,\mathrm{2d}}\) [eV/A^2] | \(G_{0,\mathrm{2d}}\) [J/m^2] |
|---|---:|---:|
| 1 | 625 | 10014 |
| 2 | 2250 | 36049 |

These are the absolute backend-scale membrane stored-energy estimates. To compare them to the measured fracture energy, we must also account for the effective width of the deleted element band.

The logic is:

Step 1: the 3D critical elastic energy density is

$$u_c \approx \frac{\sigma_c^2}{2E}.$$

Step 2: the CST backend uses membrane stress resultants. Therefore the critical membrane energy per sheet area is

$$U_{c,\mathrm{2d}} \approx \frac{\sigma_{\mathrm{2d},c}^{2}}{2E_{\mathrm{2d}}}.$$

Step 3: when a crack advances by \(\Delta a\), the scored crack surface area is \(t\Delta a\). If the element-deletion process consumes an in-plane band of width \(h_{\mathrm{eff}}\), the released membrane energy scales as \(U_{c,\mathrm{2d}} h_{\mathrm{eff}}\Delta a\). Thus

$$G_{\mathrm{est}} \approx \frac{U_{c,\mathrm{2d}} h_{\mathrm{eff}}\Delta a}{t \Delta a} = U_{c,\mathrm{2d}}\frac{h_{\mathrm{eff}}}{t}.$$

Step 4: in the selected benchmark mesh, `a = 10 A` and `t = 10 A`.
For the pure homogeneous benchmark, use one fixed theoretical fracture width
for both phases:

$$h_{\mathrm{eff}} = \frac{\sqrt{2}}{2}a.$$

For the current mesh:

```text
a = 1.0 nm
h_eff = sqrt(2)/2 * a = 0.7071 nm
```

This fixed value is used only for the pure-phase theory check. It represents
the characteristic element-deletion width for a clean straight crack in this
mesh, and it avoids folding phase-dependent terminal deletion noise into the
theoretical material benchmark.

The center-cell mesh geometry is still useful as a diagnostic. The actual
vertical interval is

```text
dx = 1.0000 nm
dy = 0.9836 nm
```

Each center-cell triangle has area

$$A_{\triangle} = \frac{dx\,dy}{4} = 0.2459\ \mathrm{nm}^{2}.$$

For a straight horizontal crack through the center-cell topology, the fracture band deletes about three triangles per horizontal cell advance. Therefore the topology-based effective width is

$$h_{\mathrm{eff}} \approx \frac{3A_{\triangle}}{dx} = \frac{3dy}{4} = 0.7377\ \mathrm{nm}.$$

This is close to, but not identical with, the fixed theoretical value. In the
benchmark tables below, the direct theory estimate is

$$G_{\mathrm{est}} \approx G_{0,\mathrm{2d}}\frac{h_{\mathrm{eff}}}{t}.$$

with fixed `h_eff = sqrt(2)/2 a`. For diagnostics, we also measure the
deleted-element band width directly:

$$h_{\mathrm{eff}} = \frac{A_{\mathrm{deleted}}}{a_1-a_0}.$$

This is not a universal material length. It is the mesh- and fracture-rule-
dependent effective width of the consumed CST element band, and it should not
replace the fixed pure-phase theory value.

Even with that caveat, the ratio between the two materials should be controlled by the same failure-energy-density scale:

\[
\frac{G_2}{G_1}
\approx
\frac{\sigma_2^2/E_2}{\sigma_1^2/E_1}.
\]

Using the current material parameters:

```text
phase 1:
  u1 = sigma1^2 / (2 E1)
     = 0.25^2 / (2*5)
     = 0.00625 GPa

phase 2:
  u2 = sigma2^2 / (2 E2)
     = 1.5^2 / (2*50)
     = 0.0225 GPa
```

Predicted ratio:

\[
u_2/u_1 = 0.0225/0.00625 = 3.6.
\]

This is the key expected ranking: phase 2 should require roughly `3-4x` more fracture work than phase 1, not `10x`. The stiffness ratio is `10x`, but phase 2 has a lower failure strain.

## Selected-Protocol Simulation Benchmark

Current leading game loading condition:

```text
episode phase 1: diag_phase1_open070_d10_xm20_r1s60
episode phase 2: diag_phase2_open070_d10_xm20_r1s60
mesh: a = 10 A
topology: center
surf_open_max_nm = 0.70
surf_d_nm = 10
surf_center_start_nm = -20
surf_center_end_frac = 0.95
steps: 1 ramp + 60 surf
minimizer: cg
```

Both homogeneous endpoint simulations fracture completely and stay essentially
horizontal. The main-crack vertical span is about `0.66 nm`, which is one
element-scale width, and the path tortuosity is `1.0`.

The pure-phase deletion-theory comparison uses fixed
`h_eff = sqrt(2)/2 a = 0.7071 nm`:

| phase | fixed \(h_{\mathrm{eff}}\) [nm] | theory \(G_{\mathrm{delete}}\) [J/m^2] | measured \(G_{\mathrm{balance}}\) [J/m^2] | measured/theory |
|---|---:|---:|---:|---:|
| 1 | 0.7071 | 7080.7 | 7427.7 | 1.049 |
| 2 | 0.7071 | 25490.5 | 24034.0 | 0.943 |

The deleted-element geometry diagnostics are:

| phase | deleted elements | deleted area [nm^2] | final extension [nm] | observed deleted-area \(h_{\mathrm{eff}}\) [nm] |
|---|---:|---:|---:|---:|
| 1 | 224 | 55.08 | 74.83 | 0.736 |
| 2 | 237 | 58.28 | 74.83 | 0.779 |

The measured energy-balance values come from:

| phase | \(W_0\) [fJ] | \(W_1\) [fJ] | \(U_0\) [fJ] | \(U_1\) [fJ] | \(W_1-W_0+U_0-U_1\) [fJ] | \(G_{\mathrm{balance}}\) [J/m^2] |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5.88 | 655.65 | 5.88 | 99.81 | 555.84 | 7427.7 |
| 2 | 21.09 | 2162.67 | 21.09 | 364.13 | 1798.54 | 24034.0 |

The important change from the earlier raw-work comparison is that residual
stored elastic energy is removed. This makes the phase-1 result essentially
match the element-deletion theory. With the fixed theoretical `h_eff`, phase 2
is about `6%` below theory. This is sufficiently close for a ranking surrogate.

For reference, the broader `d = 12 nm` protocol was also tested. The table
below uses the same fixed `h_eff = 0.7071 nm` theory for both `d` values:

| phase | protocol | theory \(G_{\mathrm{delete}}\) [J/m^2] | measured \(G_{\mathrm{balance}}\) [J/m^2] | measured/theory |
|---|---|---:|---:|---:|
| 1 | `A=0.70,d=10` | 7080.7 | 7427.7 | 1.049 |
| 2 | `A=0.70,d=10` | 25490.5 | 24034.0 | 0.943 |
| 1 | `A=0.70,d=12` | 7080.7 | 7491.2 | 1.058 |
| 2 | `A=0.70,d=12` | 25490.5 | 14822.5 | 0.582 |

This comparison is one reason to keep `d = 10 nm`: it gives much better
phase-2 agreement while preserving clean horizontal fracture in both
homogeneous endpoints.

Ratios under the selected `d = 10 nm` protocol:

| metric | phase2 / phase1 |
|---|---:|
| predicted `sigma^2/E` scale | 3.60 |
| fixed-`h_eff` deletion theory | 3.60 |
| ramp-excluded \(G_{\mathrm{balance}}\) | 3.24 |
| raw terminal external work | 3.30 |

The agreement between the predicted `sigma^2/E` scale, the deletion-theory
ratio, and the measured energy-balance ratio is the key mechanics sanity check.
The model clearly ranks phase 2 as tougher than phase 1, but not merely because
it is ten times stiffer.

## Interpretation For The Game

The homogeneous endpoints establish a mechanics-based benchmark:

- phase 1 is the low-work, weak-matrix endpoint,
- phase 2 is the higher-work, stiff/strong endpoint,
- the expected homogeneous energy ratio is about `3.6`,
- the selected-protocol simulation gives about `3.2` for the ramp-excluded
  fracture-energy balance.

For a 30% phase-2 mixture, a simple no-architecture rule-of-mixtures baseline is

\[
\frac{G_{\mathrm{mix}}}{G_1}
\approx
0.7 + 0.3(3.6)
= 1.78.
\]

Using the homogeneous phase-1 endpoint as reference:

```text
energy-balance baseline:
  7427.7 J/m^2 * 1.78 ~= 13221 J/m^2

propagation-work baseline:
  555.84 fJ * 1.78 ~= 989 fJ
```

Mixture designs that significantly exceed this are doing something structurally useful, such as crack deflection, bridging, shielding, or forcing additional ligament failure. Designs below this baseline are not using the reinforcing phase efficiently.

## Caveats

1. `G_balance` is an energy-balance estimate, not a contour J-integral.
2. The pure-phase theory comparison uses fixed `h_eff = sqrt(2)/2 a`; mixed
   designs are not compared to a single local deletion-theory value.
3. The current crack process is element deletion, so the effective fracture energy is mesh dependent.
4. The selected protocol is a fixed game loading process; it should be used for
   ranking designs under identical conditions, not for claiming calibrated
   experimental fracture toughness.
5. These values are appropriate as game-engine surrogate benchmarks, not final physical fracture toughness values.
