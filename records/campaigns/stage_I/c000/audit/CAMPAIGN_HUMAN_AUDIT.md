# Tetris-52 Campaign Human Audit: c000

This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.

- artifact role: `human_audit`
- audience: `human`
- can feed agent: `false`
- run id: `tetris52_paper_v2_learning_contract_gpt54_v2`
- knowledge condition: `random_cluster_v1`
- system goal: `full_score` / primary metric `score`
- campaign id: `c000`

## Executive Readout

- Best observed cycle: `s002`
- Best design: `midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52`
- Best objective: `0.5686`
- Campaign status: `improved`
- Evaluated designs: `45`

## Cycle Trajectory

| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `s000` | 20/20 | 15 | 0.5332 | 0.4789 | 0.4249 | 0.5332 | `midspan_staggered_process_zone_v001_tetris52` | `contract_pass` | `False` | `` |
| `s001` | 20/20 | 15 | 0.5370 | 0.4592 | 0.3730 | 0.5370 | `midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52` | `contract_pass` | `True` | `` |
| `s002` | 20/20 | 15 | 0.5686 | 0.5146 | 0.4903 | 0.5686 | `midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52` | `contract_pass` | `True` | `` |

## Agent Mechanism And Geometry

| cycle | family | mechanism hypothesis | regions | DOFs | backend report |
|---|---|---|---|---|---|
| `s000` | `midspan_staggered_process_zone` | A broad midspan vertical-staggered phase-2 zone, centered away from the outer edges, may encourage repeated crack deflection and segmented crack advance while avoiding the strong edge-connected coarse clusters that in prior observations were associated with... | central_process_zone:vertical_stagger budget=13 x=[5, 14] y=[1, 7] | process_zone_x_shift=[-1, 0, 1]<br>process_zone_stagger=[0, 1, 2] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/report.md) |
| `s001` | `midspan_staggered_process_zone_v002_local_left_bias` | Preserve the champion's single connected interior vertical-stagger process zone and centered crack-corridor engagement, but allow only small local left-biased and span-smoothing perturbations within the same broad region. The hypothesis is that keeping a br... | central_process_zone:vertical_stagger budget=13 x=[4, 15] y=[1, 7] | process_zone_x_shift=[-1, 0]<br>process_zone_y_shift=[-1, 0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001/round_000/report.md) |
| `s002` | `midspan_staggered_process_zone_v004_interior_bounds_repair` | Preserve the same single centered midspan process-zone mechanism: a vertical-stagger material region crossing the crack corridor and centerline, but repair the geometric realization so all enumerated variants remain interior to the grid. The evidence indica... | central_process_zone:vertical_stagger budget=13 x=[4, 16] y=[1, 7] | process_zone_x_shift=[0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/report.md) |

## Learning-Contract Checks

| cycle | verdict | preserve/replay | warnings | removed important features | reasons |
|---|---|---|---:|---|---|
| `s000` | `contract_pass` | `False` | 0 | `` | No prior learning contract is available for this first cycle. |
| `s001` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |
| `s002` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |

## Agent Reasoning History Checked Against FEM Evidence

This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.

### Cycle `s000`

- agent mechanism: A broad midspan vertical-staggered phase-2 zone, centered away from the outer edges, may encourage repeated crack deflection and segmented crack advance while avoiding the strong edge-connected coarse clusters that in prior observations were associated with branching/instability or edge-sensitive behavior. The cautious transferable signal from the neutral prior pack is that moderate crack-row engagement with a mesoscale connected region looked more promising than either very fine dispersion with high interface burden or very large edge-leaning coarse masses. This recipe therefore tests one simple geometry family: a single broad, constructible central staggered cloud with modest left-right and staggering variation.
- cycle best FEM design: `midspan_staggered_process_zone_v001_tetris52` with objective `0.5332`
- proposal reflection status: `supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> Geometry-only feedback supports that the proposed family was compiled faithfully as a single interior vertical-stagger process-zone subspace and remained reasonably diverse while preserving the intended mechanism geometry. This is not FEM evidence and does not support any fracture-performance claim. The family achieved 20/20 valid variants, no wall or edge warnings, and all preservation checks passed. The realized variants consistently intersect the intended crack corridor (y3–y5 count 26–27; centerline count 8–9), stay away from specimen edges (edge_phase2_count 0 throughout), and are mostly one connected 4-neighbor cluster (mean 1.05), matching the intended 'broad central connected-but-staggered cloud' geometry. Diversity is acceptable for a low-DOF family: mean pairwise Hamming 27.24, max 48, min 10. The only mild caution is that the subspace may be somewhat tight/redundant in places because several variants share very similar corridor occupancy and longest horizontal runs, and only one variant shows cluster count 2. So the mechanism geometry was preserved, compilation was robust, and the family is suitable to send onward, but next round could broaden internal morphological s...

Evidence the agent said it used:

- 20/20 valid variants; validity_rate 1.0
- harness_assessment status: ready_for_next_stage
- edge_warning_count 0 and wall_warning_count 0
- mechanism_preservation_checks all passed
- proposal_memory_diff current features match declared family: one region, vertical_stagger, x_shift, stagger, central crack-corridor intersection
- mean_cluster_count_4nbr 1.05

Geometry checks from the agent record:

- supported: Faithful realization of the declared one-region interior vertical_stagger family
- supported: Inset-from-edge placement was preserved across the whole family
- supported: Crack-corridor engagement was preserved consistently across variants
- supported: Mesoscale connectedness was preserved: nearly all variants are one connected cluster
- challenged: No clear geometry failure in this round
- challenged: Subspace spread may be narrower than ideal in some local neighborhoods because minimum pairwise Hamming is only 10
- challenged: Stagger variation may not be producing strong topological changes, since cluster count is almost always 1 and corridor occupancy is nearly constant

Human-side FEM check for the cycle best:

- score `0.5332`, crack_surface_creation `1.0000`, residual_load_capacity `0.0000`, edge_artifact_score `0.2079`, instability_penalty `0.1143`
- largest_snap_nm `8.0000`, main_crack_cell_count `37`, surface_length_nm_total `417.0716`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/figures/midspan_staggered_process_zone_v001.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence-first summary: within this batch, the best design is midspan_staggered_process_zone_v017 (x_shift=1, stagger=2) with score 0.52995. It also has the best total_crack_surface (1.0), lowest edge_artifact_score (0.2141), lowest instability_penalty (0.1), and smallest largest_snap_nm (7.0) among the tested set, while maintaining single-cluster behavior and zero off-path activity. Designs shifted left (x_shift=... | midspan_staggered_process_zone_v017 | x_shift=1 | stagger=2 | score=0.52995 | total_crack_surface=1.00000 | stable_crack_growth=0.73571 | energy_balance_effe...; midspan_staggered_process_zone_v004 | x_shift=0 | stagger=1 | score=0.46615 | total_crack_surface=0.71895 | stable_crack_growth=0.66644 | energy_balance_effe... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence-first summary: within this batch, the best design is midspan_staggered_process_zone_v019 (x_shift=0, stagger=0). It achieved the top score (0.5317), full normalized crack surface (1.0), low edge_artifact_score (0.2119, best in batch), low instability_penalty (0.1048, best in batch), and the best stable_crack_growth (0.7254). More aggressive staggering or lateral shifts did not improve the full score. The ... | v019 | x_shift=0, stagger=0 | score 0.5317 (best) | energy_balance 0.4744 | work_to_target_extension 0.0781 | total_crack_surface 1.0000 (best) | stable_crac...; v006 | x_shift=-1, stagger=2 | score 0.5233 | energy_balance 0.5295 (best in batch) | work_to_target_extension 0.1014 (best in batch) | total_crack_surface 0... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence-first summary: within this batch, the centered single-cluster vertical-stagger family with process_zone_stagger=0 and x_shift=0 produced the best overall score (v001, 0.5332), the highest total_crack_surface (1.0), the best stable_crack_growth (0.7247), the lowest edge_artifact_score (0.2079), and the lowest instability_penalty (0.1143), but essentially zero residual_load_capacity. A nearby alternative, s... | v001 | stagger=0, x_shift=0 | score 0.5332 | total_crack_surface 1.0000 | stable_crack_growth 0.7247 | energy_balance_75nm 0.4758 | work_to_target_extension ...; v012 | stagger=1, x_shift=-1 | score 0.5323 | total_crack_surface 0.8736 | stable_crack_growth 0.6802 | energy_balance_75nm 0.5493 | work_to_target_extension... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s001`

- agent mechanism: Preserve the champion's single connected interior vertical-stagger process zone and centered crack-corridor engagement, but allow only small local left-biased and span-smoothing perturbations within the same broad region. The hypothesis is that keeping a broad center-crossing staggered zone sustains high crack-surface creation, while a slight local left bias or small vertical-span smoothing may reduce edge-artifact/instability risk without breaking the connected main-path behavior seen in the champion family.
- cycle best FEM design: `midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52` with objective `0.5370`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> Geometry-only feedback supports that this family was compiled faithfully and preserved the intended champion-like mechanism geometry, with good subspace diversity, but it also shows a notable edge-contact issue that weakens the claim that the local perturbations reduced edge-risk. This is not FEM evidence and does not establish fracture performance. The learning-contract checks passed, no silent champion-feature removal was detected, all 20/20 variants are valid, the family remains non-empty with accessible DOFs, and the preserved features match the stated single-region vertical-stagger corridor-crossing concept. Diversity is acceptable-to-strong: mean pairwise Hamming is 38.13, max 68, min 16, indicating the family did not collapse into near-duplicates, though some nearby variants remain fairly similar. Mechanism geometry is mostly retained across the family: mean cluster count is 1.25, most variants are single-cluster, all variants intersect the centerline/corridor by construction, and corridor occupancy stays high (26-33) with centerline occupancy tightly centered (10-11). However, the family-level warning is important: 13 of 20 valid variants touch specimen edges, despite th...

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- Learning contract verdict: contract_pass
- No silent champion-feature removal detected
- Preserved features include single region, vertical_stagger, centerline/corridor intersection
- Removed feature in memory diff was dof_parameter:stagger; added dof_parameter:y_shift
- Mechanism checks passed: all_selected_variants_valid, non-empty subspace, DOFs available

Geometry checks from the agent record:

- supported: Champion-like single connected interior process-zone concept was mostly preserved
- supported: Vertical-stagger single-region subspace compiled faithfully
- supported: Centerline and crack-corridor engagement remained consistently present
- supported: Subspace stayed meaningfully diverse rather than collapsing to one layout
- challenged: Edge avoidance did not improve at family level: 13/20 valid variants show edge contact warnings
- challenged: The stated interior/no-edge-seeking intent was not reliably maintained under the new perturbation envelope
- challenged: Some variants split into 2 clusters, so connectedness was not perfectly preserved across the whole family
- challenged: Selected set includes several edge-touching variants, which weakens representation of the intended safer local-bias/smoothing mechanism

Human-side FEM check for the cycle best:

- score `0.5370`, crack_surface_creation `0.7102`, residual_load_capacity `0.5139`, edge_artifact_score `0.3067`, instability_penalty `0.1524`
- largest_snap_nm `10.6667`, main_crack_cell_count `23`, surface_length_nm_total `287.5486`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001/round_000/figures/midspan_staggered_process_zone_v002_local_left_bias_v003.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence-first: in this local-left-bias/y-shift batch, the best score is v000 at 0.52890, but it is still below the provided global/campaign champion v001 at 0.53318. v000 also shows load-bearing off-path partial fracture with 13 secondary_or_off_path_cell_count, target_progress 0.42619, and much worse edge_artifact_score 0.45872 despite high residual_load_capacity 0.54091. Among target-extension-reaching variants... | midspan_staggered_process_zone_v002_local_left_bias_v000 | x_shift=-1 | y_shift=-1 | score=0.52890 | failure_mode=load_bearing_off_path_partial | total_crack...; midspan_staggered_process_zone_v002_local_left_bias_v008 | x_shift=-1 | y_shift=0 | score=0.51483 | failure_mode=target_extension_reached | total_crack_surfa... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence-first: in the current fixed subspace (local left-bias with x_shift in {-1,0} and y_shift in {-1,0,1}), the best newly observed design is midspan_staggered_process_zone_v002_local_left_bias_v018 at score 0.52599, but it does not exceed the provided global/campaign champion midspan_staggered_process_zone_v001 at score 0.53318. Across the current batch and cumulative within-cycle record, the local-left-bias ... | GLOBAL_CHAMPION midspan_staggered_process_zone_v001 | x_shift=0 | stagger=0 | score=0.53318 | total_crack_surface=1.00000 | stable_crack_growth=0.72468 | ene...; WITHIN-CYCLE BEST midspan_staggered_process_zone_v002_local_left_bias_v000 | x_shift=-1 | y_shift=-1 | score=0.52890 | total_crack_surface=0.83878 | stable_c... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence-first: in this fixed subspace, the current batch best is midspan_staggered_process_zone_v002_local_left_bias_v003 with score 0.53700, which exceeds the provided global/campaign champion midspan_staggered_process_zone_v001 at 0.53318. However, the new best does so with materially lower total_crack_surface (0.71024 vs 1.00000), worse edge_artifact_score (0.30675 vs 0.20790), worse instability_penalty (0.152... | midspan_staggered_process_zone_v002_local_left_bias_v003 | x_shift=0 | y_shift=0 | score=0.53700 | total_crack_surface=0.71024 | stable_crack_growth=0.68852 ...; midspan_staggered_process_zone_v002_local_left_bias_v002 | x_shift=-1 | y_shift=0 | score=0.47196 | total_crack_surface=0.71242 | stable_crack_growth=0.61905... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s002`

- agent mechanism: Preserve the same single centered midspan process-zone mechanism: a vertical-stagger material region crossing the crack corridor and centerline, but repair the geometric realization so all enumerated variants remain interior to the grid. The evidence indicates the prior failure was caused by the y_shift=1 state pushing the already broadened region out of bounds, not by a packing inability inside a valid region. Therefore the revision keeps the one-region crack-interception idea and narrows the DOF subspace to in-bounds local perturbations only.
- cycle best FEM design: `midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52` with objective `0.5686`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only evidence supports the repair hypothesis at the constructibility and mechanism-preservation level. The proposed subspace appears to have been compiled faithfully: all 20/20 variants are valid, with no out-of-bounds, overlap, edge-contact, or wall warnings, directly matching the stated goal of removing the failing y_shift branch and restoring an interior-only family. The core mechanism geometry was preserved: the family remains a single-region vertical-stagger process zone intersecting the crack corridor (y3–y5) and centerline y4, and the learning-contract check reports no silent champion-feature removal. Diversity was also retained despite narrowing the DOFs: mean pairwise Hamming is 28.3, max 44, min 8, indicating meaningful within-family variation from packing/seed realization, though a few near-duplicate pairs remain. The single-cluster intent is only partially supported: mean cluster count is 1.4, many variants are single-cluster, but some selected and family members still realize 2–3 clusters, so the geometry subspace did not fully enforce one connected realization. This is geometry-proxy evidence only and does not establish fracture performance.

Evidence the agent said it used:

- Family validity_rate = 1.0 with valid_variant_count = 20/20.
- Invalid variant count = 0; no recurring out-of-bounds or overlap diagnostics reported.
- edge_warning_count = 0 and wall_warning_count = 0.
- Mechanism preservation checks all passed: all_selected_variants_valid, design_subspace_or_regions_not_empty, design_dofs_available.
- Learning contract verdict = contract_pass with reason: no silent champion-feature removal detected.
- Proposal-memory diff shows preserved features: single region, vertical_stagger, intersects_centerline_y4, intersects_crack_corridor_y3_y5, x_shift retained; removed feature limited to y_shift DOF.

Geometry checks from the agent record:

- supported: Constructibility repair succeeded: removing the failing y_shift branch and retracting the y-range produced an entirely valid enumerated family.
- supported: The subspace was compiled faithfully as an interior-only one-region family with no harness-repaired failures evident.
- supported: The stated mechanism geometry was preserved: single central process-zone, vertical-stagger pattern, centerline/corridor intersection retained.
- supported: The family remains reasonably diverse even with only x_shift as explicit DOF, suggesting repeated packings did not collapse to one geometry.
- challenged: The stronger 'single connected realization' intent was not fully enforced; some variants still split into 2 or 3 clusters.
- challenged: Diversity is adequate overall, but min pairwise Hamming = 8 indicates a few variants are fairly similar, so the narrowed subspace has some local redundancy.
- challenged: Added feature 'near_right_exit' appears in memory diff, so horizontal drift should be monitored to ensure the family does not gradually bias away from the originally centered interpretation, even though current corridor/centerline engagement remains preserved.

Human-side FEM check for the cycle best:

- score `0.5686`, crack_surface_creation `0.8519`, residual_load_capacity `0.4795`, edge_artifact_score `0.2558`, instability_penalty `0.2667`
- largest_snap_nm `18.6667`, main_crack_cell_count `31`, surface_length_nm_total `346.9626`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v016.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence-first summary: in the current batch, midspan_staggered_process_zone_v004_interior_bounds_repair_v018 is the best design with score 0.53775, slightly exceeding the provided current/global champion midspan_staggered_process_zone_v002_local_left_bias_v003 at 0.53700. However, that score gain comes with a mixed fracture-performance profile relative to the champion: v018 has higher stable_crack_growth (0.71406... | midspan_staggered_process_zone_v004_interior_bounds_repair_v018 | x_shift=0 | score=0.53775 (best current batch) | total_crack_surface=0.74292 | stable_crack...; midspan_staggered_process_zone_v004_interior_bounds_repair_v000 | x_shift=0 | score=0.50978 | total_crack_surface=0.90850 | stable_crack_growth=0.51429 | ene... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence-first summary: in the current batch, midspan_staggered_process_zone_v004_interior_bounds_repair_v016 is best by score at 0.56863, exceeding the provided current/global champion midspan_staggered_process_zone_v002_local_left_bias_v003 at 0.53700. Within the current fixed subspace record, v016 is also above the earlier within-cycle best v018 at 0.53775. Compared with the global champion v003, v016 improves ... | midspan_staggered_process_zone_v004_interior_bounds_repair_v016 | x_shift=0 | score=0.56863 | total_crack_surface=0.85185 | stable_crack_growth=0.61135 | ene...; midspan_staggered_process_zone_v004_interior_bounds_repair_v004 | x_shift=0 | score=0.51464 | total_crack_surface=0.85403 | stable_crack_growth=0.66190 | ene... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence-first summary: in the current batch, the best design is midspan_staggered_process_zone_v004_interior_bounds_repair_v017 at score 0.53216, but within the provided within-cycle record it does not exceed the fixed-subspace champion v016 at 0.56863, and it also remains below the campaign/global score leader v003 at 0.53700 only in the sense that v003 is the memory control while v016 is the better current-cycl... | midspan_staggered_process_zone_v004_interior_bounds_repair_v017 | x_shift=1 | score=0.53216 | total_crack_surface=0.96732 | stable_crack_growth=0.60714 | ene...; midspan_staggered_process_zone_v004_interior_bounds_repair_v008 | x_shift=0 | score=0.52142 | total_crack_surface=0.80392 | stable_crack_growth=0.61294 | ene... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |


## Representative FEM Evidence

These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.

### Physics Evidence Scan

| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52` | `s002` | 0.5686 | 0.8519 | 0.4795 | 0.2558 | 18.6667 | 31 | 346.9626 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_external_work.svg) |
| `midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52` | `s001` | 0.5370 | 0.7102 | 0.5139 | 0.3067 | 10.6667 | 23 | 287.5486 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_external_work.svg) |
| `midspan_staggered_process_zone_v001_tetris52` | `s000` | 0.5332 | 1.0000 | 0.0000 | 0.2079 | 8.0000 | 37 | 417.0716 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_external_work.svg) |
| `midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52` | `s002` | 0.5573 | 0.6885 | 0.9459 | 0.3165 | 15.6667 | 26 | 282.4067 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_external_work.svg) |
| `midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52` | `s002` | 0.5378 | 0.7429 | 0.4695 | 0.2933 | 8.3333 | 27 | 288.8717 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_external_work.svg) |
| `midspan_staggered_process_zone_v012_tetris52` | `s000` | 0.5323 | 0.8736 | 0.0585 | 0.2494 | 13.6667 | 30 | 350.7969 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_external_work.svg) |

### Representative Designs

### 1. `midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52`

- reason: `cycle_best`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1`
- score: `0.5686`
- score terms: crack_surface_creation `0.8519`, residual_load_capacity `0.4795`, edge_artifact_score `0.2558`, instability_penalty `0.2667`, work_to_target_extension `0.1133`, energy_balance_effective_75nm `0.5192`
- FEM metrics: largest_snap_nm `18.6667`, final_to_peak_force_ratio `0.1335`
- crack summary: main_crack_cell_count `31`, active_cell_count `31`, edge_crack_cell_count `1`, surface_length_nm_total `346.9626`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v016.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.........2..22......
....22..222.222.....
....222.222.22222...
....222.222.22222...
......222.222.222...
......22..222.2.2...
......22...2........
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v016.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v016_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 2. `midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52`

- reason: `cycle_best`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2`
- score: `0.5370`
- score terms: crack_surface_creation `0.7102`, residual_load_capacity `0.5139`, edge_artifact_score `0.3067`, instability_penalty `0.1524`, work_to_target_extension `0.1034`, energy_balance_effective_75nm `0.4806`
- FEM metrics: largest_snap_nm `10.6667`, final_to_peak_force_ratio `0.1568`
- crack summary: main_crack_cell_count `23`, active_cell_count `23`, edge_crack_cell_count `1`, surface_length_nm_total `287.5486`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001/round_000/figures/midspan_staggered_process_zone_v002_local_left_bias_v003.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.......222..........
....22..22..2222....
....222.22222222....
....222.22.22222....
....22.222222222....
....22.2..22.222....
...........2........
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001/round_000/figures/midspan_staggered_process_zone_v002_local_left_bias_v003.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s001_fem_b2_r000_midspan_staggered_process_zone_v002_local_left_bias_v003_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 3. `midspan_staggered_process_zone_v001_tetris52`

- reason: `cycle_best`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2`
- score: `0.5332`
- score terms: crack_surface_creation `1.0000`, residual_load_capacity `0.0000`, edge_artifact_score `0.2079`, instability_penalty `0.1143`, work_to_target_extension `0.0781`, energy_balance_effective_75nm `0.4758`
- FEM metrics: largest_snap_nm `8.0000`, final_to_peak_force_ratio `0.0000`
- crack summary: main_crack_cell_count `37`, active_cell_count `37`, edge_crack_cell_count `1`, surface_length_nm_total `417.0716`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/figures/midspan_staggered_process_zone_v001.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.......2.2..222.....
......222222222.....
.....222222222......
.....2.22222222.....
......22222.222.....
......222222222.....
.......2..22........
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/figures/midspan_staggered_process_zone_v001.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v001_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 4. `midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1`
- score: `0.5573`
- score terms: crack_surface_creation `0.6885`, residual_load_capacity `0.9459`, edge_artifact_score `0.3165`, instability_penalty `0.2238`, work_to_target_extension `0.1003`, energy_balance_effective_75nm `0.4035`
- FEM metrics: largest_snap_nm `15.6667`, final_to_peak_force_ratio `0.6209`
- crack summary: main_crack_cell_count `26`, active_cell_count `26`, edge_crack_cell_count `1`, surface_length_nm_total `282.4067`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v011.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.......2............
.....2222222.222....
.....2222222.222.2..
.....222222.22.222..
.....2.222.222.222..
.......222.222.2.2..
............2.......
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v011.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b1_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v011_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 5. `midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0`
- score: `0.5378`
- score terms: crack_surface_creation `0.7429`, residual_load_capacity `0.4695`, edge_artifact_score `0.2933`, instability_penalty `0.1190`, work_to_target_extension `0.0897`, energy_balance_effective_75nm `0.4870`
- FEM metrics: largest_snap_nm `8.3333`, final_to_peak_force_ratio `0.1470`
- crack summary: main_crack_cell_count `27`, active_cell_count `28`, edge_crack_cell_count `1`, surface_length_nm_total `288.8717`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v018.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.........2..22......
....22..222.22......
....222.222.222.2...
....2222.22222.22...
....22222.222.222...
.....2222..22.2.2...
.....2.2............
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002/round_000/figures/midspan_staggered_process_zone_v004_interior_bounds_repair_v018.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s002_fem_b0_r000_midspan_staggered_process_zone_v004_interior_bounds_repair_v018_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 6. `midspan_staggered_process_zone_v012_tetris52`

- reason: `high_objective`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2`
- score: `0.5323`
- score terms: crack_surface_creation `0.8736`, residual_load_capacity `0.0585`, edge_artifact_score `0.2494`, instability_penalty `0.1952`, work_to_target_extension `0.1090`, energy_balance_effective_75nm `0.5493`
- FEM metrics: largest_snap_nm `13.6667`, final_to_peak_force_ratio `0.0128`
- crack summary: main_crack_cell_count `30`, active_cell_count `30`, edge_crack_cell_count `1`, surface_length_nm_total `350.7969`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/figures/midspan_staggered_process_zone_v012.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....222.22.........
....2222.22222......
.....222222222......
....222.22.222......
....22.2222222......
....222222.222......
....22..2...........
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000/round_000/figures/midspan_staggered_process_zone_v012.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c000_s000_fem_b2_r000_midspan_staggered_process_zone_v012_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

## Human Audit Questions

- Did the agent actually use concrete FEM evidence, or only restate its prior mechanism?
- Did the agent's stated mechanism agree with crack path, stress/load history, and score terms?
- Did the fixed mechanism remain stable across cycles while geometry/subspace changed locally?
- Did the local optimizer perform the within-cycle search while the agent handled between-cycle scientific revision?
- Did improvement come from preserving a champion feature, local perturbation, geometry repair, or objective noise?
- Did the mechanism explanation match the design plot and crack-history plots for the representative cases?
- Was the limiting issue agent physics interpretation, geometry compilation validity, local optimizer coverage, or FEM objective tradeoff?

## Raw Evidence Roots

- run root: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2`
- campaign state: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c000/campaign_state.json`
- campaign memory: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c000/campaign_memory.json`
- backend runs: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/backend_runs`
- FEM episodes: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes`
