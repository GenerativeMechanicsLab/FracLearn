# FracLearn Dimensional-Conventions Audit

## Status and scope

This report audits the dimensional conventions used by the archived FracLearn
FEM runs. It traces the material library, membrane coefficients, CST kernel,
accepted adaptive-run inputs, postprocessing conversions, one homogeneous
benchmark, and one manuscript composite case.

No archived result, score, trajectory, or campaign record was changed. Values
identified below as "archived" remain the immutable historical record. The
corrected values are interpretations of those records in physical SI units.

## Verified conclusion

The solver was supplied with membrane coefficients expressed numerically in a
bar-based convention, while the postprocessor interpreted the resulting force
and energy numbers as LAMMPS `metal` quantities (`eV/A` and `eV`). This creates
one common multiplicative factor

```text
S = 1.602176634e6
```

in reported absolute forces, work, energies, and energy-release quantities.
The factor is the number of bar in `1 eV/A^3`.

This issue does not invalidate the archived crack paths or damage decisions.
Both Young's modulus and strength carried the same factor, so strains,
`sigma_1/sigma_c`, element deletion, and other dimensionless mechanics were
unchanged. The homogeneous measured/reference ratios also remain unchanged
because the same factor appears in numerator and denominator.

The correction does change the physical interpretation of absolute force and
energy axes. The benchmark demonstrates internal consistency of the deletion
model and its material ranking, not agreement at the previously labeled
absolute `J/m2` scale.

## End-to-end dimensional trace

### Material and thickness

The archived material library specifies

```text
effective sheet thickness t = 10 A = 1 nm

phase 1: E = 5 GPa,  sigma_c = 0.25 GPa, nu = 0.35
phase 2: E = 50 GPa, sigma_c = 1.50 GPa, nu = 0.28
```

The selected homogeneous deletion-theory check uses an in-plane effective
deletion-band width

```text
h_eff = sqrt(2)/2 * mesh_a = 7.0710678 A = 0.7071068 nm.
```

`h_eff` is not the specimen thickness. It is the mesh-scale width of material
consumed as the crack advances.

### Archived coefficient construction

The input builder used

```text
E_2d_num       = E_3d[GPa]       * 1e4[bar/GPa] * t[A]
strength_2d_num = sigma_c[GPa]   * 1e4[bar/GPa] * t[A].
```

For phase 1 this gives `E_2d_num=500000` and
`strength_2d_num=25000`. These numbers have dimensions `bar A`, whereas a CST
element operating consistently in LAMMPS `metal` units requires membrane
coefficients in `eV/A^2`.

The unit-correct coefficients would be

```text
E_2d[eV/A^2]       = E_3d[GPa]     * t[A] / 160.2176634
strength_2d[eV/A^2] = sigma_c[GPa] * t[A] / 160.2176634.
```

Thus:

| phase | E_2d [eV/A^2] | strength_2d [eV/A^2] |
|---|---:|---:|
| 1 | 0.312075454 | 0.015603773 |
| 2 | 3.120754537 | 0.093622636 |

### Kernel and postprocessing

The CST kernel forms membrane stress from `E_2d`, computes energy density as
`0.5 strain:stress`, multiplies it by element area, and forms force through
`B^T stress * area`. With the archived bar-based coefficient numbers, the raw
quantities therefore have the following dimensions and physical conversions:

| Archived raw quantity | Actual raw dimension | Correct physical conversion |
|---|---|---|
| element energy or boundary work | `bar A^3` | `U[eV] = U_raw * 6.241509074e-7` |
| reaction force | `bar A^2` | `F[nN] = F_raw * 1e-6` |
| energy release | `bar A` | `G[J/m2] = G_raw * 1e-5` |

The historical postprocessor instead applied the standard conversions from
`eV`, `eV/A`, and `eV/A^2`, producing values larger by `S`.

The accepted adaptive inputs use `thickness_ang=10.0` when converting membrane
stress back to three-dimensional GPa. Consequently, the archived adaptive
`stress_yy_3d_gpa` and nodal GPa stress fields do not require the factor `S`
correction. Some generated but non-authoritative `app_input.in` templates still
show the original `3.6 A` thickness; the actual accepted adaptive calculations
used `adaptive_init.in` and `adaptive_candidate.in`, both with `10.0 A`.

LAMMPS virial `pressure_*_bar` fields inherit the incompatible metal-unit
interpretation and should not be used as physical pressure evidence. The
custom membrane-to-GPa stress fields are the appropriate archived stress
quantities.

## Corrected homogeneous benchmark

For a maximum-principal-stress deletion rule, the physical reference is

```text
u_c = sigma_c^2 / (2 E)                          [J/m3]
G_delete = u_c * h_eff                           [J/m2].
```

Equivalently, using membrane quantities,

```text
U_c,2d = sigma_c,2d^2 / (2 E_2d)
G_delete = U_c,2d * h_eff / t.
```

The sheet thickness cancels between `U_c,2d` and the scored fracture area;
`h_eff` remains.

For phase 1:

```text
G_delete = (0.25e9 Pa)^2 / (2 * 5e9 Pa) * 0.7071068e-9 m
         = 0.004419417 J/m2.
```

The archived `7080.687 J/m2` is exactly this value multiplied by `S`.

| Phase | Archived reference [J/m2] | Correct reference [J/m2] | Archived measured [J/m2] | Correct measured [J/m2] | Measured/reference |
|---|---:|---:|---:|---:|---:|
| 1 | 7080.687266 | 0.004419417 | 7427.727505 | 0.004636023 | 1.049012 |
| 2 | 25490.474158 | 0.015909903 | 24033.954650 | 0.015000815 | 0.942860 |

The reported ratios `1.049` and `0.943` remain valid. They verify that the
energy balance follows the expected deletion-energy scale in the solver's
common numerical convention. They do not establish physical toughness values
near `10^4 J/m2`.

The exact historical homogeneous response streams no longer exist. The values
above come from the surviving exact aggregate records. A later same-protocol
homogeneous archive was used only to verify the generated coefficient and
thickness conventions; it was not substituted for either historical result.

## Manuscript composite-case check

The checked composite is the Phase-1 benchmark design

```text
c002/s001/b1/v005
terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52
archived design_v4 score = 0.5916454931981011.
```

Its archived and physically interpreted quantities are:

| Quantity | Archived record | Correct physical interpretation |
|---|---:|---:|
| peak paired reaction | 5.8427096e6 nN | 3.6467325 nN |
| final paired reaction | 621249.148 nN | 0.3877532 nN |
| fracture-energy balance | 1031.9102 fJ | 0.000644068 fJ |
| effective 75-nm energy balance | 13758.8029 J/m2 | 0.008587569 J/m2 |
| terminal external work | 1393.0945 fJ | 0.000869501 fJ |
| design_v4 score | 0.5916454932 | unchanged historical score |

The crack geometry, target progress, failure classification, fracture-pattern
metrics, and force ratios are unchanged.

## Consequences for the paper and repository

### Documentation

The absolute benchmark and composite force/energy values must be described
with the corrected units above. Existing claims that the archived absolute
values are directly consistent with the nominal GPa parameters are incorrect.
The defensible benchmark claim is internal dimensional consistency after the
unit correction, with measured/reference ratios of `1.049` and `0.943`.

The synthetic phase parameters and nanometer deletion width imply millijoule-
per-square-meter fracture energies. These values should be presented as a
mesh- and rule-dependent game material scale, not calibrated collagen or
mineral toughness.

### Figure axes and exported tables

Before manuscript use, apply the explicit conversion to displayed copies of:

- reaction-force axes and any `*_reaction_force*` plots;
- external-work, potential-energy, and strain-energy axes;
- energy-release and `G` axes;
- columns labeled `*_eV`, `*_fJ`, `*_nN`, or `*_j_per_m2` that originated from
  the archived CST force/energy outputs.

Do not rescale crack length, surfing position, displacement, topology,
deletion state, force ratios, or the custom accepted adaptive GPa stress
fields.

### Implementation

For future physically dimensioned runs, either:

1. convert `E_2d` and `strength_2d` to `eV/A^2` before passing them to
   `angle_style fem/cst`; or
2. retain the bar-based computational convention but explicitly label and
   convert every kernel force and energy output from `bar A^2` and `bar A^3`.

The first option is clearer. A unit-correct rerun must also scale every
force-based minimization tolerance and every dimensional score-normalization
reference. Otherwise it will not reproduce the archived numerical trajectory
or score despite the constitutive ratios being unchanged.

### Historical normalized scores

Do not recompute or alter historical scores merely by relabeling the outputs.
Their dimensional saturation references were calibrated in the same archived
computational convention. The archived scores and campaign rankings remain the
paper record. A future unit-correct implementation can reproduce the same
dimensionless score terms only if all associated dimensional reference values
are converted by the same factor.

## Source records and provenance

Repository-tracked records:

- `paper_results/game_validation/raw/homogeneous/energy_benchmark.csv`
- `paper_results/game_validation/raw/homogeneous/energy_benchmark.json`
- `paper_results/game_validation/raw/homogeneous/metadata.json`
- `paper_results/game_validation/raw/homogeneous/source_availability.json`
- `paper_results/game_validation/source_notes/02_homogeneous_material_benchmark.md`
- `paper_results/fem_evidence/cycle_leaders/phase1/c002/s001/result.json`
- `paper_results/fem_evidence/cycle_leaders/phase1/c002/s001/case_manifest.json`
- `reproducibility/run_configs/git_head.txt`
- `reproducibility/fem_trajectory/case_manifest.json`

Original backend records inspected:

```text
lammps_dev_fem/test/fem_cst_patch/material_design_game/
  phase_library_bio_moderate.json
  game_common.py
  adaptive_episode.py
  score_episode.py

lammps_dev_fem/src/FEM/
  fem_cst_kernel.cpp
  angle_fem_cst.cpp

material_design_agent_game/experiments_tetris_paper_v2/random_cluster_v1/
  tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes/
  tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_
  terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/
```

Provenance identifiers:

| Record | Commit |
|---|---|
| FEM backend provenance | `bf52a376271551c1ee2c73232dad7a3c7c2d941c` |
| frozen agent/harness snapshot | `b29b78c774b0d110c50e4a5cecc3ee60d6f294d8` |
| homogeneous paper bundle | `31c6d5ad8c176da2de7739d76a2c48245eebe296` |

The original episode does not contain a separate embedded Git hash. The IDs
above are the provenance commits recorded by the reproducibility package and
the paper evidence bundle.
