# Tetris-52 Campaign Human Audit: c003

This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.

- artifact role: `human_audit`
- audience: `human`
- can feed agent: `false`
- run id: `tetris52_paper_v2_learning_contract_gpt54_v2`
- knowledge condition: `random_cluster_v1`
- system goal: `full_score` / primary metric `score`
- campaign id: `c003`

## Executive Readout

- Best observed cycle: `s002`
- Best design: `left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52`
- Best objective: `0.5253`
- Campaign status: `improved`
- Evaluated designs: `45`

## Cycle Trajectory

| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `s000` | 20/20 | 15 | 0.4734 | 0.4028 | 0.3244 | 0.4734 | `left_entry_ladder_deflector_v008_tetris52` | `contract_pass` | `False` | `` |
| `s001` | 20/20 | 15 | 0.4796 | 0.4224 | 0.3925 | 0.4796 | `left_entry_ladder_deflector_recenter_repair_v003_tetris52` | `contract_pass` | `True` | `` |
| `s002` | 20/20 | 15 | 0.5253 | 0.4690 | 0.4146 | 0.5253 | `left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52` | `contract_pass` | `True` | `` |

## Agent Mechanism And Geometry

| cycle | family | mechanism hypothesis | regions | DOFs | backend report |
|---|---|---|---|---|---|
| `s000` | `left_entry_ladder_deflector` | A single interior diagonal-chain phase-2 region placed in the left-to-mid portion of the specimen may create earlier but still on-path crack engagement than the prior right-terminal hook, while avoiding the centered full-width interception of the midspan st... | left_entry_ladder_zone:diagonal_chain budget=13 x=[2, 12] y=[1, 7] | ladder_zone_x_recentering=[-1, 0, 1]<br>ladder_zone_density_tuning=[-1, 0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000/round_000/report.md) |
| `s001` | `left_entry_ladder_deflector_recenter_repair` | Preserve the campaign mechanism as a single upstream-left diagonal-chain process zone that intersects the center crack corridor, but repair the geometry subspace by excluding the harmful far-left placement corner and by slightly broadening the admissible ch... | left_entry_ladder_zone:diagonal_chain budget=13 x=[3, 13] y=[1, 8] | ladder_zone_x_recentering_repaired=[0, 1]<br>ladder_zone_density_control_vs_clean_comparator=[-1, 0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001/round_000/report.md) |
| `s002` | `left_entry_ladder_deflector_recenter_bandwidth_repair` | Preserve the campaign mechanism as a single near-left-entry diagonal chain that intersects y4 and the y3-y5 crack corridor, but slightly broaden and interior-shift the admissible chain envelope so the champion replay remains available while nearby variants ... | left_entry_ladder_zone:diagonal_chain budget=13 x=[3, 14] y=[1, 8] | ladder_zone_x_recentering_control_vs_centered=[0, 1]<br>ladder_zone_density_and_chain_width=[-1, 0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/report.md) |

## Learning-Contract Checks

| cycle | verdict | preserve/replay | warnings | removed important features | reasons |
|---|---|---|---:|---|---|
| `s000` | `contract_pass` | `False` | 0 | `` | No prior learning contract is available for this first cycle. |
| `s001` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |
| `s002` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |

## Agent Reasoning History Checked Against FEM Evidence

This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.

### Cycle `s000`

- agent mechanism: A single interior diagonal-chain phase-2 region placed in the left-to-mid portion of the specimen may create earlier but still on-path crack engagement than the prior right-terminal hook, while avoiding the centered full-width interception of the midspan stagger family and the bilateral separation of the dual-flank channel family. The proposed mechanism is a left-entry ladder/deflector: the crack is hypothesized to meet a slanted mesoscale chain soon after initiation, then be guided through a sequence of local kinks and short reorientations as it crosses the chain toward midspan. Relative to prior campaigns, the novelty is in crack-interaction location (upstream-left interior), connectivity/organization (single oblique chain rather than centered vertical stagger or dual compact flanks with an empty corridor), and expected signature (early controlled zig-zag main-path engagement rather...
- cycle best FEM design: `left_entry_ladder_deflector_v008_tetris52` with objective `0.4734`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only feedback supports that the proposed left_entry_ladder_deflector subspace was compiled faithfully and is ready to advance as a geometry-defined mechanism family, but only at the level of geometric plausibility and family quality control, not fracture performance. The intended mechanism geometry was largely preserved: the family is a single-region, interior, diagonal-chain family near the left-entry corridor, with all 20/20 variants valid, no edge or wall warnings, and the declared features present in the proposal-memory diff. Diversity was also preserved at a healthy but controlled level: mean pairwise Hamming is 19.85, max 42, min 6, indicating substantial family spread without complete drift out of class. Mechanism coherence is strong because the family stays mostly single-cluster (mean cluster count 1.05), intersects the crack corridor y3-y5 heavily (mean 40.4 interface edges; corridor counts mostly 24-29), and keeps centerline participation at 8-10 cells. The main geometric weakness is that the family may be somewhat too uniform in one respect: every listed variant has longest_horizontal_phase2_run = 9, and most variants are exactly one cluster, so the purpo...

Evidence the agent said it used:

- 20/20 valid variants; validity_rate = 1.0
- No invalid variants and no recurring overlap/out-of-bounds diagnostics
- edge_warning_count = 0 and wall_warning_count = 0
- harness_assessment status = ready_for_next_stage
- proposal_memory_diff shows intended added features: near_left_entry, pattern:diagonal_chain, region_count:1, material_region_count:1, intersects_centerline_y4, intersects_crack_corridor_y3_y5
- mechanism_preservation_checks all passed

Geometry checks from the agent record:

- supported: Faithful compilation of the declared family: one broad primary material region with diagonal_chain organization
- supported: Interior placement away from specimen edges is strongly supported by zero edge and wall warnings and zero edge phase-2 counts
- supported: The left-to-mid crack-corridor interaction intent is supported by corridor occupancy and centerline intersection across the family
- supported: Single-cluster or near-single-cluster intent is largely preserved, with mean cluster count near 1
- challenged: The geometry proxy does not establish earlier crack engagement, on-path tortuosity, work-to-target improvement, crack-surface generation, or suppression of off-path fracture; those are FEM questions
- challenged: The intended contrast between looser sequential engagement and denser barrier-like realizations is not clearly separated in the compiled geometry because several family-wide metrics are very constant, especially longest horizontal run
- challenged: Strict single-cluster preservation is not universal because at least one selected variant (v008) has two clusters
- challenged: Because this is first-cycle geometry evidence with no prior contract baseline, novelty relative to prior successful families is only supported descriptively, not comparatively

Human-side FEM check for the cycle best:

- score `0.4734`, crack_surface_creation `0.6928`, residual_load_capacity `0.2970`, edge_artifact_score `0.3145`, instability_penalty `0.0071`
- largest_snap_nm `0.5000`, main_crack_cell_count `1`, surface_length_nm_total `278.7029`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000/round_000/figures/left_entry_ladder_deflector_v008.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: this batch evaluated 5 left_entry_ladder_deflector variants. Best batch/cycle variant is v008 at score 0.47343 with x_shift=1, density_bias=1, but it failed by functional_bypass_fracture with target_progress 0.00714, off_path_penalty 0.99686, secondary_or_off_path_cell_count 25, and phase2_cluster_count 2. Best clean/on-path variant is v002 at score 0.46001 with x_shift=1, density_bias=-1, ta... | v008: score 0.47343; x_shift=1; density_bias=1; failure_mode=functional_bypass_fracture; target_progress 0.00714; off_path_penalty 0.99686; secondary_or_off_...; v002: score 0.46001; x_shift=1; density_bias=-1; failure_mode=target_extension_reached; target_progress 1.0; off_path_penalty 0.0; secondary_or_off_path_cell... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: this batch evaluated 5 left_entry_ladder_deflector variants, all target-reaching, all with off_path_penalty/secondary_or_off_path_cell_count = 0, and all with phase2_cluster_count = 1. Batch-best was v001 (x_shift=0, density_bias=-1) at score 0.41445. Other rows were v014 (x_shift=1, density_bias=0) 0.40281, v017 (x_shift=1, density_bias=1) 0.39721, v006 (x_shift=-1, density_bias=1) 0.35727, ... | v001 | x_shift=0, density_bias=-1 | score 0.41445 | target_extension_reached | phase2_cluster_count 1 | edge_artifact 0.40000 | energy_balance 0.47692 | inst...; v014 | x_shift=1, density_bias=0 | score 0.40281 | target_extension_reached | phase2_cluster_count 1 | edge_artifact 0.43860 | energy_balance 0.45891 | insta... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: in this batch, v016 was best at score 0.45968 with x_shift=0, density_bias=1, single cluster, target_extension_reached, no off-path cells, total_crack_surface 0.60566, work_to_target_extension 0.09269, residual_load_capacity 0.21225, edge_artifact_score 0.35971, instability_penalty 0.18095. Other clean on-path rows were weaker: v005 at 0.42803 (x_shift=1, density_bias=0), v004 at 0.41283 (x_s... | Batch row v016: score 0.45968; x_shift=0; density_bias=1; failure_mode target_extension_reached; phase2_cluster_count=1; secondary_or_off_path_cell_count=0; ...; Batch row v005: score 0.42803; x_shift=1; density_bias=0; target_extension_reached; phase2_cluster_count=1; secondary_or_off_path_cell_count=0; total_crack_s... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s001`

- agent mechanism: Preserve the campaign mechanism as a single upstream-left diagonal-chain process zone that intersects the center crack corridor, but repair the geometry subspace by excluding the harmful far-left placement corner and by slightly broadening the admissible chain envelope toward the interior. The hypothesis is that the same left-entry ladder mechanism can be tested more cleanly when the chain remains near-left but not edge-crowded, still crosses y4 and y3-y5, and allows right-recentered or centered realizations that may reduce edge interaction while preserving early oblique crack engagement.
- cycle best FEM design: `left_entry_ladder_deflector_recenter_repair_v003_tetris52` with objective `0.4796`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only feedback supports that the proposed repaired subspace was compiled faithfully and preserved the intended mechanism geometry, but it did not achieve the intended edge-interaction cleanup. All 20/20 variants are valid, the single-region diagonal-chain family remained intact, and the learning-contract audit found no silent champion-feature removal. Diversity is acceptable-to-good at the family level (mean pairwise Hamming 16.93, max 28), though there is some local redundancy because the minimum pairwise Hamming drops to 6. Mechanism preservation is strongly supported by the invariant geometry signatures: every variant forms a single 4-neighbor cluster, all selected checks passed, and corridor/centerline occupancy stays consistently high. The main failure of the repair objective is that every valid variant still triggers edge contact warnings (20/20), so excluding x_shift=-1 and shifting the region inward was not sufficient to remove edge-crowding behavior in compiled realizations. This is geometry evidence only, not FEM, so the correct conclusion is about subspace faithfulness and harness behavior, not fracture performance.

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- Learning contract verdict = contract_pass with reason: no silent champion-feature removal detected
- Proposal-memory diff shows preserved features exactly match reference family features; removed_features = [] at feature level
- Mechanism preservation checks all passed: all_selected_variants_valid, design_subspace_or_regions_not_empty, design_dofs_available
- Mean cluster count (4-neighbor) = 1.0 across family
- Mean interface edges (4-neighbor) = 41.7

Geometry checks from the agent record:

- supported: The repaired family compiled faithfully: all variants are valid with no invalid-variant diagnostics.
- supported: The intended mechanism geometry was preserved: single primary region, diagonal_chain pattern, near-left entry, centerline y4 intersection, and crack-corridor y3-y5 engagement remained present.
- supported: No silent ablation or mechanism switching occurred relative to the reference family.
- supported: The family remained meaningfully diverse overall, with substantial pairwise Hamming spread and varied block usage compositions.
- challenged: The repair did not solve edge-contact behavior: all 20/20 valid variants still show edge_contact_warning.
- challenged: The intended suppression of harmful far-left edge crowding is not demonstrated geometrically, because edge warnings persisted universally.
- challenged: Local redundancy remains in the subspace, as indicated by min pairwise Hamming = 6; some variants are quite similar.
- challenged: The y-range broadening did not produce any observed multi-cluster variation; compiled realizations stayed at cluster count 1 throughout, so that exploratory geometric degree of freedom had little visible effect in this batch.

Human-side FEM check for the cycle best:

- score `0.4796`, crack_surface_creation `0.7865`, residual_load_capacity `0.3490`, edge_artifact_score `0.4960`, instability_penalty `0.1381`
- largest_snap_nm `9.6667`, main_crack_cell_count `12`, surface_length_nm_total `228.6140`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001/round_000/figures/left_entry_ladder_deflector_recenter_repair_v003.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: this repaired-subspace batch evaluated 5 left_entry_ladder_deflector_recenter_repair variants. Batch best and current within-cycle champion is v005 at score 0.45259 with x_shift=1 and density_bias=1, but it failed by functional_bypass_fracture, with target_progress 0.32143, off_path_penalty 0.51754, secondary_or_off_path_cell_count 9, edge_crack_cell_count 3, and very high edge_artifact_score... | v005: score 0.45259; x_shift=1; density_bias=1; failure_mode=functional_bypass_fracture; target_progress 0.32143; off_path_penalty 0.51754; secondary_or_off_...; v000: score 0.45134; x_shift=0; density_bias=-1; failure_mode=target_extension_reached; target_progress 1.0; off_path_penalty 0.0; secondary_or_off_path_cell... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: current batch tested 5 left_entry_ladder_deflector_recenter_repair variants. Batch-best is v004 at score 0.43790 with x_shift=0 and density_bias=1; it reached target_extension with off_path-free behavior (secondary_or_off_path_cell_count 0), phase2_cluster_count 1, edge_artifact_score 0.35336, instability_penalty 0.12857, total_crack_surface 0.61656, and work_to_target_extension 0.07514. Othe... | v004: score 0.43790; x_shift=0; density_bias=1; failure_mode=target_extension_reached; secondary_or_off_path_cell_count 0; edge_crack_cell_count 1; phase2_cl...; v013: score 0.41402; x_shift=1; density_bias=-1; failure_mode=target_extension_reached; secondary_or_off_path_cell_count 0; edge_crack_cell_count 1; phase2_c... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: this batch tested 5 left_entry_ladder_deflector_recenter_repair variants inside the same preserved diagonal-chain mechanism. Best row is v003 at score 0.47957 with x_shift=1, density_bias=0, failure_mode=functional_bypass_fracture, target_progress 0.42619, off_path_penalty 0.35714, secondary_or_off_path_cell_count 7, edge_artifact_score 0.49603, instability_penalty 0.13810, residual_load_capa... | v003: score 0.47957; x_shift=1; density_bias=0; failure_mode=functional_bypass_fracture; target_progress 0.42619; off_path_penalty 0.35714; secondary_or_off_...; v012: score 0.46752; x_shift=0; density_bias=-1; failure_mode=functional_bypass_fracture; target_progress 0.35476; off_path_penalty 0.40856; secondary_or_off... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s002`

- agent mechanism: Preserve the campaign mechanism as a single near-left-entry diagonal chain that intersects y4 and the y3-y5 crack corridor, but slightly broaden and interior-shift the admissible chain envelope so the champion replay remains available while nearby variants can reduce edge concentration and instability. The working hypothesis is that the score-producing feature is still early oblique engagement from a left-entry diagonal ladder, and that modest widening of the chain corridor plus controlled x recentring may retain the champion-like crack interaction while giving the harness more legal packings that avoid the artifact-prone edge-crowded realizations.
- cycle best FEM design: `left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52` with objective `0.5253`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> Geometry-only feedback supports that the proposed subspace was compiled faithfully and preserved the intended mechanism class, but it did not achieve the hoped-for inward repair on edge concentration. All 20/20 variants are valid, the learning contract passes, and the preserved feature audit shows the same single near-left-entry diagonal-chain region intersecting y4 and the y3-y5 corridor with both x_shift and density_bias controls retained. Diversity is adequate but not broad: mean pairwise Hamming is 17.33, max 30, while min 6 indicates some near-duplicate realizations. Mechanism geometry appears consistently preserved across the family: every variant remains a single 4-neighbor cluster, with centerline occupancy 6-9 and corridor occupancy 21-25, matching the intended left-entry ladder/corridor interaction. However, the repair hypothesis that modest broadening/recentering would reduce edge concentration is not supported by this geometry proxy batch, because all 20 valid variants still trigger edge-contact warnings and edge_phase2_count remains nontrivial at 3-6 across the set.

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- Learning contract verdict = contract_pass with no silent champion-feature removal detected
- Proposal memory diff shows all reference features preserved and no removed features
- Single-region mechanism retained: region_count/material_region_count = 1 and pattern diagonal_chain preserved
- Mechanism checks passed: all_selected_variants_valid, design_subspace_or_regions_not_empty, design_dofs_available
- Family mean_cluster_count_4nbr = 1.0, indicating one connected phase-2 cluster across variants

Geometry checks from the agent record:

- supported: The subspace compiled faithfully with no invalid variants or harness repairs needed
- supported: The stated mechanism geometry was preserved: one primary near-left-entry diagonal-chain region intersecting y4 and the y3-y5 corridor
- supported: Champion-control DOFs were preserved inside the family; no silent ablation occurred
- supported: The family maintained some geometric diversity rather than collapsing to a single realization
- challenged: The intended inward repair of edge concentration was not realized in geometry proxy terms: every valid variant still touched specimen edges
- challenged: The broadened envelope did not produce any edge-warning-free branch
- challenged: Some variants remain quite similar geometrically (min pairwise Hamming 6), so local redundancy is present
- challenged: Edge-phase occupancy remains persistent at 3-6 cells, suggesting the admissible envelope still allows or favors edge-crowded packings

Human-side FEM check for the cycle best:

- score `0.5253`, crack_surface_creation `0.8736`, residual_load_capacity `0.0370`, edge_artifact_score `0.2494`, instability_penalty `0.2095`
- largest_snap_nm `14.6667`, main_crack_cell_count `30`, surface_length_nm_total `351.7969`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v016.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: this batch tested 5 left_entry_ladder_deflector_recenter_bandwidth_repair variants. Batch/cycle best is v011 at score 0.50964 with x_shift=1 and density_bias=1, failure_mode=target_extension_reached, off_path_penalty 0.0, secondary_or_off_path_cell_count 0, phase2_cluster_count 1, edge_artifact_score 0.26596, total_crack_surface 0.81917, work_to_target_extension 0.09630, and residual_load_cap... | v011: score 0.50964; x_shift=1; density_bias=1; failure_mode=target_extension_reached; target_progress 1.0; off_path_penalty 0.0; secondary_or_off_path_cell_...; v000: score 0.48752; x_shift=0; density_bias=-1; failure_mode=target_extension_reached; target_progress 1.0; off_path_penalty 0.10494; secondary_or_off_path_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: this batch evaluated 5 left_entry_ladder_deflector_recenter_bandwidth_repair variants in the preserved diagonal-chain mechanism. Batch best is v018 at score 0.50449 with x_shift=0 and density_bias=-1; it failed by functional_bypass_fracture, with secondary_or_off_path_cell_count 7, edge_crack_cell_count 2, edge_artifact_score 0.39683, instability_penalty 0.20952, total_crack_surface 0.93246, ... | v017: score 0.44060; x_shift=1; density_bias=1; failure_mode=target_extension_reached; secondary_or_off_path_cell_count 0; edge_crack_cell_count 1; phase2_cl...; v005: score 0.47993; x_shift=1; density_bias=1; failure_mode=load_bearing_off_path_partial; target_progress 0.49762; secondary_or_off_path_cell_count 6; edge... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: this batch tested 5 left_entry_ladder_deflector_recenter_bandwidth_repair variants. Best row is v016 at score 0.52533 with x_shift=0, density_bias=1, failure_mode=target_extension_reached, secondary_or_off_path_cell_count 0, phase2_cluster_count 1, edge_artifact_score 0.24938, energy_balance 0.52879, work_to_target_extension 0.10064, residual_load_capacity 0.03702, stable_crack_growth 0.68095... | v016: score 0.52533; x_shift=0; density_bias=1; failure_mode=target_extension_reached; target_progress 1.0; off_path_penalty 0.0; secondary_or_off_path_cell_...; v007: score 0.48201; x_shift=1; density_bias=-1; failure_mode=functional_bypass_fracture; target_progress 0.56905; off_path_penalty 0.25540; secondary_or_off... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |


## Representative FEM Evidence

These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.

### Physics Evidence Scan

| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52` | `s002` | 0.5253 | 0.8736 | 0.0370 | 0.2494 | 14.6667 | 30 | 351.7969 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_repair_v003_tetris52` | `s001` | 0.4796 | 0.7865 | 0.3490 | 0.4960 | 9.6667 | 12 | 228.6140 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_v008_tetris52` | `s000` | 0.4734 | 0.6928 | 0.2970 | 0.3145 | 0.5000 | 1 | 278.7029 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52` | `s002` | 0.5096 | 0.8192 | 0.0509 | 0.2660 | 14.6667 | 31 | 325.4311 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52` | `s002` | 0.5045 | 0.9325 | 0.1888 | 0.3968 | 14.6667 | 18 | 293.9857 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52` | `s002` | 0.4875 | 0.7146 | 0.0588 | 0.4115 | 12.0000 | 26 | 283.2432 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52` | `s002` | 0.4820 | 0.7974 | 0.3138 | 0.4796 | 10.0000 | 14 | 255.6574 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_external_work.svg) |
| `left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52` | `s002` | 0.4815 | 0.6558 | 0.1394 | 0.3322 | 13.0000 | 23 | 267.7571 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_external_work.svg) |

### Representative Designs

### 1. `left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52`

- reason: `cycle_best`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2`
- score: `0.5253`
- score terms: crack_surface_creation `0.8736`, residual_load_capacity `0.0370`, edge_artifact_score `0.2494`, instability_penalty `0.2095`, work_to_target_extension `0.1006`, energy_balance_effective_75nm `0.5288`
- FEM metrics: largest_snap_nm `14.6667`, final_to_peak_force_ratio `0.0081`
- crack summary: main_crack_cell_count `30`, active_cell_count `30`, edge_crack_cell_count `1`, surface_length_nm_total `351.7969`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v016.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...22222............
...2222222..........
....222222..........
....22222222........
......2222222.2.....
.......22222222.....
........2222222.....
............222.....
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v016.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v016_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 2. `left_entry_ladder_deflector_recenter_repair_v003_tetris52`

- reason: `cycle_best`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2`
- score: `0.4796`
- score terms: crack_surface_creation `0.7865`, residual_load_capacity `0.3490`, edge_artifact_score `0.4960`, instability_penalty `0.1381`, work_to_target_extension `0.0840`, energy_balance_effective_75nm `0.4382`
- FEM metrics: largest_snap_nm `9.6667`, final_to_peak_force_ratio `0.0869`
- crack summary: main_crack_cell_count `12`, active_cell_count `19`, edge_crack_cell_count `2`, surface_length_nm_total `228.6140`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001/round_000/figures/left_entry_ladder_deflector_recenter_repair_v003.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
....222222..........
....2222222.........
....2.222222........
.....22222222.......
......22222222......
........222222......
.........222222.....
...........2222.....
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001/round_000/figures/left_entry_ladder_deflector_recenter_repair_v003.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s001_fem_b2_r000_left_entry_ladder_deflector_recenter_repair_v003_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 3. `left_entry_ladder_deflector_v008_tetris52`

- reason: `cycle_best`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0`
- score: `0.4734`
- score terms: crack_surface_creation `0.6928`, residual_load_capacity `0.2970`, edge_artifact_score `0.3145`, instability_penalty `0.0071`, work_to_target_extension `0.0786`, energy_balance_effective_75nm `0.4279`
- FEM metrics: largest_snap_nm `0.5000`, final_to_peak_force_ratio `0.0742`
- crack summary: main_crack_cell_count `1`, active_cell_count `26`, edge_crack_cell_count `1`, surface_length_nm_total `278.7029`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000/round_000/figures/left_entry_ladder_deflector_v008.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
....22..2...........
...22.2.2222........
.....22222222.......
....222222222.......
....222222222.......
.....222222222......
.......2222222......
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000/round_000/figures/left_entry_ladder_deflector_v008.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s000_fem_b0_r000_left_entry_ladder_deflector_v008_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 4. `left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0`
- score: `0.5096`
- score terms: crack_surface_creation `0.8192`, residual_load_capacity `0.0509`, edge_artifact_score `0.2660`, instability_penalty `0.2095`, work_to_target_extension `0.0963`, energy_balance_effective_75nm `0.5132`
- FEM metrics: largest_snap_nm `14.6667`, final_to_peak_force_ratio `0.0109`
- crack summary: main_crack_cell_count `31`, active_cell_count `31`, edge_crack_cell_count `1`, surface_length_nm_total `325.4311`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v011.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....22.22..........
....2222222.........
.....2222222........
....22222222..2.....
......222222222.....
.......2..222222....
...........22222....
............2222....
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v011.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v011_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 5. `left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1`
- score: `0.5045`
- score terms: crack_surface_creation `0.9325`, residual_load_capacity `0.1888`, edge_artifact_score `0.3968`, instability_penalty `0.2095`, work_to_target_extension `0.0963`, energy_balance_effective_75nm `0.5037`
- FEM metrics: largest_snap_nm `14.6667`, final_to_peak_force_ratio `0.0456`
- crack summary: main_crack_cell_count `18`, active_cell_count `25`, edge_crack_cell_count `2`, surface_length_nm_total `293.9857`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v018.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...2222.............
...222222...........
...2.222222.........
...222222222........
......2222222.2.....
.......22222222.....
........2222222.....
............222.....
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v018.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v018_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 6. `left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0`
- score: `0.4875`
- score terms: crack_surface_creation `0.7146`, residual_load_capacity `0.0588`, edge_artifact_score `0.4115`, instability_penalty `0.1714`, work_to_target_extension `0.1103`, energy_balance_effective_75nm `0.5502`
- FEM metrics: largest_snap_nm `12.0000`, final_to_peak_force_ratio `0.0108`
- crack summary: main_crack_cell_count `26`, active_cell_count `30`, edge_crack_cell_count `2`, surface_length_nm_total `283.2432`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v000.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....222............
...2222222..........
...22222222.........
....22222222........
.......22222222.....
........2222222.....
........2222222.....
.........2222.......
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v000.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b0_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v000_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 7. `left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2`
- score: `0.4820`
- score terms: crack_surface_creation `0.7974`, residual_load_capacity `0.3138`, edge_artifact_score `0.4796`, instability_penalty `0.1429`, work_to_target_extension `0.0852`, energy_balance_effective_75nm `0.4478`
- FEM metrics: largest_snap_nm `10.0000`, final_to_peak_force_ratio `0.0782`
- crack summary: main_crack_cell_count `14`, active_cell_count `20`, edge_crack_cell_count `2`, surface_length_nm_total `255.6574`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v007.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
....22222...........
....2222222.........
.....2222222........
.....222222222......
.......2222222.2....
........22222222....
...........22222....
.............222....
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v007.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b2_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v007_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 8. `left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1`
- score: `0.4815`
- score terms: crack_surface_creation `0.6558`, residual_load_capacity `0.1394`, edge_artifact_score `0.3322`, instability_penalty `0.1857`, work_to_target_extension `0.1017`, energy_balance_effective_75nm `0.5159`
- FEM metrics: largest_snap_nm `13.0000`, final_to_peak_force_ratio `0.0318`
- crack summary: main_crack_cell_count `23`, active_cell_count `23`, edge_crack_cell_count `1`, surface_length_nm_total `267.7571`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v004.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...222..............
...2222222..........
...222.222..........
....22222222........
......222222222.....
.....22.222222......
.........222222.....
.........22222......
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002/round_000/figures/left_entry_ladder_deflector_recenter_bandwidth_repair_v004.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c003_s002_fem_b1_r000_left_entry_ladder_deflector_recenter_bandwidth_repair_v004_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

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
- campaign state: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c003/campaign_state.json`
- campaign memory: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c003/campaign_memory.json`
- backend runs: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/backend_runs`
- FEM episodes: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes`
