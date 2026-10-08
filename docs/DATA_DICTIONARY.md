# Data dictionary

## Learning-curve tables

`records/tables/phase1_learning_curves.csv` contains the accepted best design
for each Stage I cycle. `score` is that cycle's accepted score and
`best_so_far` is the cumulative campaign maximum.

`records/tables/phase2_learning_curves.csv` adds the principal dimensionless
score terms and the signed gap to the Stage I benchmark. The no-prior control
uses the same columns in `phase2_no_prior_control_curve.csv`.

`records/tables/full_score_records.csv` contains all archived evaluated-design
score records represented in the paper archive. It includes phase, campaign,
cycle, batch, variant identity, status, score protocol, component terms, and
selected physical diagnostics.

## FEM histories

`game_history_clean.csv` preserves every accepted loading state without
smoothing or resampling. Principal columns include:

| Column | Meaning | Native/reporting unit |
|---|---|---|
| `surf_center_ang` | Traveling opening-field center | angstrom |
| `surf_open_ang` | Opening amplitude | angstrom |
| `top_ry`, `bottom_ry` | Top/bottom reaction resultants | bar angstrom squared |
| `external_work_eV` | Cumulative external work | eV |
| `potential_energy_eV` | Stored potential energy | eV |
| `crack_extension_nm` | Connected crack extension | nm |

The plotted total reaction is

```text
(abs(top_ry) + abs(bottom_ry)) * 1e-6
```

in nN. Archived files are not silently rescaled. The complete dimensional
audit is `records/game_validation/DIMENSIONAL_CONVENTIONS_AUDIT.md`.

## Crack records

`crack_surface_edges.csv` contains mesh-resolved fracture edges and node or
element identifiers. `deleted_elements_with_node_ids.csv` or
`final_deleted_element_ids.csv`, where available, records deleted-element
membership. The corresponding design and tetromino assignments are stored with
each selected case.

## Logical source identifiers

Strings beginning with `archive://` replace machine-local source roots in the
public export. They are provenance labels, not downloadable URLs. Their use does
not change any score, design, history, or physical quantity.
