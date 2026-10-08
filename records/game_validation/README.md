# Fracture-Game Validation Evidence

This folder is a curated copy of already-completed mechanics calculations used
to support the paper. No simulation was rerun when this evidence was copied.

## Provenance

Source root:

```text
archive://fem-source/test/fem_cst_patch/material_design_game/key_results
```

The source files remain unchanged. The copied notes document the selected
open-0.70 surfing-boundary protocol, the homogeneous element-deletion
benchmark, the four-case mechanics comparison, the diagonal symmetry audit,
and the 16-case 20-by-9 design suite.

## Canonical Validation Results

- Mesh spacing: 1 nm (`mesh_a = 10 A`) with center-cell CST topology.
- Specimen: 100 by 50 nm strip with a 25 nm precrack.
- A dimensional audit found that archived absolute force and energy values were
  converted from a bar-based membrane convention as if they were LAMMPS
  `metal` energy units. See `DIMENSIONAL_CONVENTIONS_AUDIT.md` before using any
  absolute force, work, energy, or `G` value.
- Pure phase 1: corrected physical `G_balance = 0.0046360 J/m2`, compared with
  `G_delete = 0.0044194 J/m2` (`measured/theory = 1.049`). The immutable
  archived values are `7427.7` and `7080.7 J/m2`, respectively.
- Pure phase 2: corrected physical `G_balance = 0.0150008 J/m2`, compared with
  `G_delete = 0.0159099 J/m2` (`measured/theory = 0.943`). The immutable
  archived values are `24034.0` and `25490.5 J/m2`, respectively.
- Both pure-phase cracks are straight, have tortuosity 1.0, and have an
  element-scale vertical span of about 0.66 nm.
- The measured phase-2/phase-1 energy ratio is 3.24, compared with the
  predicted `sigma_c^2/E` ratio of 3.60.
- The 16-case suite separates direct crack-corridor reinforcement, crack-tip
  shielding, staggered toughening, symmetric controls, random layouts,
  crack-arresting partial responses, edge bypass, and snap-through.

These results validate a controlled mechanics-grounded ranking environment.
They do not assert that the element-deletion energy is a mesh-independent
material toughness.

## Paper Use

- `DIMENSIONAL_CONVENTIONS_AUDIT.md`: required unit audit and corrected physical
  interpretation of archived force and energy outputs.
- `source_notes/02_homogeneous_material_benchmark.md`: deletion-energy check.
- `source_notes/09_finalized_game_protocol_and_metrics.md`: frozen loading and
  measurement protocol.
- `source_notes/10_open070_four_case_metric_evaluation.md`: why a scalar
  toughness or peak-force objective is insufficient.
- `source_notes/12_diagonal_mirror_audit.md`: symmetry evidence.
- `source_notes/14_quad20x9_suite_results.md`: calibrated benchmark suite.
- `tables/`: machine-readable existing results.
- `figures/`: existing raster previews and vector/PDF paper assets.
