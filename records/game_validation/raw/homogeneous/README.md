# FracLearn Figure S1: Homogeneous Validation Source Data

This bundle assembles the surviving evidence for the two homogeneous fracture-test diagnostics:

- `diag_phase1_open070_d10_xm20_r1s60`
- `diag_phase2_open070_d10_xm20_r1s60`

No simulation was run and no historical result was modified.

## Files

- `shared_mesh_nodes.csv`: undeformed node IDs and coordinates, with protected-grip flags.
- `shared_mesh_elements.csv`: CST connectivity, centroids, region flags, and phase-specific angle types.
- `shared_mesh.npz`: compressed numeric copy of the same shared mesh.
- `initial_crack_and_protected_regions.csv`: initial slit and unbreakable loading-buffer definitions.
- `case_crack_state_summary.csv`: exact surviving final crack/deletion aggregates for both historical runs.
- `response_history_landmarks.csv`: reported ramp-end and final energy states.
- `response_characteristics.csv`: exact surviving peak, onset, 70-nm, and final paired-force summaries.
- `energy_benchmark.csv` and `energy_benchmark.json`: complete deletion-theory calculation reproducing `1.049` and `0.943`.
- `metadata.json`: geometry, mesh, material, loading, units, conversions, and source paths.
- `source_availability.json`: explicit machine-readable record of retained and missing raw fields.
- `manifest.json`: hashes and provenance classes for this bundle.

The tracked historical crack-path panel remains at `../../figures/homogeneous_crack_paths.png`.

## Provenance Boundary

The original two `episodes/diag_phase*` directories are no longer present. Their large restart/candidate/visual streams were handled by the May 2026 scratch cleanup, and the episode directories were subsequently removed. Exact aggregate metrics and energy landmarks survived in the benchmark notes and CSV tables.

The undeformed mesh is deterministic and shared by both homogeneous phases. It is exported from an archived same-protocol phase-1 run after checking the expected topology, spacing, grip width, node count, element count, and precrack count. This source is used **only** for geometry/connectivity; it is not relabeled as either historical response run.

Because the exact accepted-state streams did not survive, this bundle does not invent or substitute:

- every accepted load-history row,
- separate `top_ry` and `bottom_ry` histories,
- per-state element damage arrays,
- exact final deleted-element ID lists.

Those omissions are recorded in `source_availability.json`. `response_history_landmarks.csv` contains only the surviving ramp-end/final values and says so in its provenance column.

## Energy Check

For each phase, the backend converts the nominal 3D GPa parameters into 2D membrane coefficients and evaluates

```text
G0_2d = strength_2d^2 / (2 E_2d)
G_delete = G0_2d * (h_eff / thickness)
h_eff = sqrt(2)/2 * mesh_a
G_balance = 1000 * fracture_energy_numerator_fJ / crack_extension_nm
```

With `mesh_a = thickness = 10 A`, the calculated measured/reference ratios are:

```text
phase 1: 7427.7275 / 7080.6873 = 1.049012 -> 1.049
phase 2: 24033.9547 / 25490.4742 = 0.942860 -> 0.943
```

The reported absolute values are not inconsistent with the nominal GPa inputs. GPa values are converted to membrane resultants; the critical membrane energy density is then multiplied by the mesh-scale deletion-band width and normalized by sheet thickness. Consequently, the values are effective, mesh- and protocol-dependent backend fracture energies, not calibrated bulk toughnesses.
