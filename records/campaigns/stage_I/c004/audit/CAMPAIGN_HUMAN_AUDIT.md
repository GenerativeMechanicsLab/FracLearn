# Tetris-52 Campaign Human Audit: c004

This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.

- artifact role: `human_audit`
- audience: `human`
- can feed agent: `false`
- run id: `tetris52_paper_v2_learning_contract_gpt54_v2`
- knowledge condition: `random_cluster_v1`
- system goal: `full_score` / primary metric `score`
- campaign id: `c004`

## Executive Readout

- Best observed cycle: `s001`
- Best design: `upper_lower_braid_gate_process_zone_refinement_v004_tetris52`
- Best objective: `0.5667`
- Campaign status: `improved`
- Evaluated designs: `45`

## Cycle Trajectory

| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `s000` | 20/20 | 15 | 0.3183 | 0.3127 | 0.3067 | 0.3183 | `upper_lower_braid_gate_process_zone_v008_tetris52` | `contract_pass` | `False` | `` |
| `s001` | 20/20 | 15 | 0.5667 | 0.3618 | 0.3238 | 0.5667 | `upper_lower_braid_gate_process_zone_refinement_v004_tetris52` | `contract_pass` | `True` | `` |
| `s002` | 20/20 | 15 | 0.5625 | 0.4356 | 0.3591 | 0.5625 | `upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52` | `contract_pass` | `True` | `` |

## Agent Mechanism And Geometry

| cycle | family | mechanism hypothesis | regions | DOFs | backend report |
|---|---|---|---|---|---|
| `s000` | `upper_lower_braid_gate_process_zone` | Test a new mechanism distinct from prior centered vertical-stagger, dual-flank protected-channel, and single diagonal-hook families: two broad interior phase-2 bands placed above and below the nominal crack corridor, with a narrow central empty gate kept ph... | upper_braid_band:horizontal_band budget=6 x=[4, 16] y=[5, 7]<br>central_gate:empty_cluster budget=0 x=[8, 11] y=[3, 5]<br>lower_braid_band:horizontal_band budget=7 x=[4, 16] y=[1, 3] | shared_band_x_recentering=[-1, 0, 1]<br>gate_width_tuning=[3, 4] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000/round_000/report.md) |
| `s001` | `upper_lower_braid_gate_process_zone_refinement` | Preserve the campaign control mechanism: two horizontal phase-2 bands above and below the crack corridor with a central empty gate near the right-half process zone. The local refinement hypothesis is that keeping the same split-band plus gate topology, whil... | upper_braid_band:horizontal_band budget=6 x=[5, 17] y=[5, 8]<br>central_gate:empty_cluster budget=0 x=[9, 12] y=[3, 5]<br>lower_braid_band:horizontal_band budget=7 x=[5, 17] y=[1, 4] | shared_band_x_recentering=[0, 1]<br>gate_width_tuning=[3, 4] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001/round_000/report.md) |
| `s002` | `upper_lower_braid_gate_process_zone_refinement_v2` | Preserve the campaign mechanism: an upper horizontal band and lower horizontal band of phase-2 material separated by an explicit central empty gate near the right-half process zone. The local refinement hypothesis is that keeping the champion control topolo... | upper_braid_band:horizontal_band budget=6 x=[5, 17] y=[4, 8]<br>central_gate:empty_cluster budget=0 x=[9, 12] y=[3, 5]<br>lower_braid_band:horizontal_band budget=7 x=[5, 17] y=[1, 5] | shared_band_x_recentering=[0, 1]<br>gate_width_tuning=[3, 4] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/report.md) |

## Learning-Contract Checks

| cycle | verdict | preserve/replay | warnings | removed important features | reasons |
|---|---|---|---:|---|---|
| `s000` | `contract_pass` | `False` | 0 | `` | No prior learning contract is available for this first cycle. |
| `s001` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |
| `s002` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |

## Agent Reasoning History Checked Against FEM Evidence

This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.

### Cycle `s000`

- agent mechanism: Test a new mechanism distinct from prior centered vertical-stagger, dual-flank protected-channel, and single diagonal-hook families: two broad interior phase-2 bands placed above and below the nominal crack corridor, with a narrow central empty gate kept phase-1 near midspan. The hypothesis is that splitting the 13 tetrominoes into an upper and lower interior braid around a small central gate can force the main crack to choose and then re-engage between vertically offset toughened zones, promoting on-path tortuosity and distributed crack-surface creation without relying on a full-width midspan barrier or a far-downstream hook. Expected crack-path signature for later FEM testing: a mostly single main crack that passes through or near the central gate, then kinks upward or downward into one band and may reorient back toward the opposite band downstream, rather than bypassing around spec...
- cycle best FEM design: `upper_lower_braid_gate_process_zone_v008_tetris52` with objective `0.3183`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> Geometry-only evidence supports that the proposed upper/lower braid-with-gate subspace was compiled faithfully, remained constructible, and preserved its stated mechanism geometry at the family level. All 20/20 variants are valid with no overlap, wall, or edge warnings, which strongly supports faithful execution of the declared low-dimensional region recipe. The intended interior character is also well preserved: edge_phase2_count is 0 for all listed variants, centerline_phase2_count is 0 throughout, and no continuous wall warnings appear, consistent with maintaining a central gate rather than collapsing into a full barrier. Diversity is adequate to strong for a first-cycle mechanism screen: mean pairwise Hamming is 30.5, max is 52, and selected variants span cluster counts 3-4, corridor occupancy 12-14, and interface edges 68-76. The main geometric caveat is that realizations are heavily dominated by I tetrominoes and tend toward long horizontal runs of 8-9 cells, so the 'braid' aspect may be weaker than the recipe language suggests; the family appears more like two broad horizontal interior bands separated by a preserved central corridor/gate than a richly interwoven morpholog...

Evidence the agent said it used:

- All 20 of 20 variants are valid; validity_rate = 1.0.
- No invalid variants, no recurring overlap or out-of-bounds diagnostics.
- Harness assessment status is ready_for_next_stage, explicitly as a debugging/readiness label not a FEM score.
- edge_warning_count = 0 and wall_warning_count = 0 at family level.
- For every listed variant, centerline_phase2_count = 0.
- For every listed variant, continuous_wall_warning = false.

Geometry checks from the agent record:

- supported: Faithful compilation of the declared 3-region subspace with 2 DOFs.
- supported: Interior placement is strongly preserved; the family does not rely on specimen-edge contact.
- supported: The central gate concept appears geometrically preserved because centerline occupancy is consistently zero and no continuous wall forms.
- supported: The family maintains crack-corridor engagement without turning into a full-width barrier, as corridor occupancy remains substantial while centerline stays open.
- challenged: The 'braid' descriptor is only weakly evidenced geometrically; the realizations are dominated by long horizontal banding rather than obviously interwoven mesoscale structure.
- challenged: Shape diversity is limited because I tetrominoes dominate most variants, suggesting a narrower realized morphological subspace than the recipe language may imply.
- challenged: Some variants are relatively close (minimum pairwise Hamming = 12), so there is mild local redundancy within the family.
- challenged: Because feedback is geometry-only, sequential upper/lower re-engagement and tortuosity remain untested mechanism expectations rather than supported outcomes.

Human-side FEM check for the cycle best:

- score `0.3183`, crack_surface_creation `0.4924`, residual_load_capacity `0.0000`, edge_artifact_score `0.4425`, instability_penalty `0.0571`
- largest_snap_nm `4.0000`, main_crack_cell_count `15`, surface_length_nm_total `208.9194`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000/round_000/figures/upper_lower_braid_gate_process_zone_v008.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: all 5 evaluated upper_lower_braid_gate_process_zone variants were target_extension_reached, had secondary_or_off_path_cell_count=0, and showed the same straight main-crack bbox ix 5–19 at iy 4 with active_cell_count 15 and edge_crack_cell_count 1. Batch scores were tightly clustered but uniformly low: 0.30674–0.31830. The within-cycle best is v008 (x_shift=1, corridor_width=3) at 0.31830. Acr... | v008: x_shift=1, corridor_width=3, score 0.31830, total_crack_surface 0.49237, work_to_target_extension 0.04105, energy_balance_effective_75nm 0.26381, insta...; v009: x_shift=-1, corridor_width=4, score 0.31609, total_crack_surface 0.49673, work_to_target_extension 0.04406, energy_balance_effective_75nm 0.28159, inst... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: all five current-batch variants were target_extension_reached with identical crack-path summary at the coarse level (main crack confined to iy=4 from ix=5 to 19, secondary_or_off_path_cell_count=0, active_cell_count=15, edge_crack_cell_count=1). Current-batch scores were tightly clustered from 0.30967 to 0.31646. Batch best was v015 (x_shift=-1, corridor_width=4) at 0.31646, but it did not be... | v002: x_shift=1, corridor_width=3, score=0.30967, energy_balance_effective_75nm=0.26678, total_crack_surface=0.49673, work_to_target_extension=0.04124, edge_...; v014: x_shift=1, corridor_width=3, score=0.31043, energy_balance_effective_75nm=0.26291, total_crack_surface=0.49020, work_to_target_extension=0.04092, edge_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: all 5 current-batch rows are target_extension_reached, off-path-free, and share the same observed crack bbox/main-crack row at iy=4 with active_cell_count=15 and secondary_or_off_path_cell_count=0. Current-batch scores are tightly clustered at 0.30669-0.31438, with best v019=0.31438. Within-cycle cumulative best remains v008=0.31830 from b0, so this batch did not improve the fixed-subspace ch... | Current batch best v019: score 0.3143756322942504; corridor_width=3; x_shift=0; phase2_cluster_count=3; edge_artifact_score 0.4444444444444445; energy_balanc...; Current batch v003: score 0.3141220912392166; corridor_width=4; x_shift=-1; phase2_cluster_count=3; edge_artifact_score 0.4424778761061947; energy_balance_ef... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s001`

- agent mechanism: Preserve the campaign control mechanism: two horizontal phase-2 bands above and below the crack corridor with a central empty gate near the right-half process zone. The local refinement hypothesis is that keeping the same split-band plus gate topology, while broadening the lower band slightly and keeping the gate width and x-position as controlled local DOFs, may allow more constructible low-cluster realizations and modestly improve crack-band engagement without switching mechanisms. This is a hypothesis for later FEM testing, not a measured performance claim.
- cycle best FEM design: `upper_lower_braid_gate_process_zone_refinement_v004_tetris52` with objective `0.5667`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only feedback supports that this refinement family was compiled faithfully, preserved the intended split-band plus central-gate mechanism geometry, and retained meaningful within-family diversity. All 20/20 variants are valid, the learning contract passed, and no champion-feature removal or silent pattern replacement was detected. The core prescribed topology appears preserved: two horizontal phase-2 bands, a central empty gate, right-half placement near the exit, corridor/centerline interaction, and the same 3-region 2-material structure. Diversity is adequate to good for a local refinement subspace, with mean pairwise Hamming 29.86, max 46, and selected variants spanning cluster counts 2-3 and corridor occupancy 11-14. The main geometric failure mode is edge interaction: 18 of 20 valid variants touch specimen edges, including all selected variants, which weakens confidence that the broadened envelopes are staying in a clean interior-process-zone regime. There is no wall-formation problem, and constructibility is strong because validity is perfect, but the subspace likely overuses boundary-adjacent placements. Thus the stated mechanism geometry is supported, the co...

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- learning_contract_evaluation: contract_pass with reason 'No silent champion-feature removal detected.'
- proposal_memory_diff shows preserved_features match reference features and removed_features is empty
- mechanism_preservation_checks all passed: selected variants valid, subspace not empty, design DOFs available
- family metrics: mean_pairwise_hamming = 29.863, min_pairwise_hamming = 14, max_pairwise_hamming = 46
- family metrics: mean_cluster_count_4nbr = 3.3, mean_interface_edges_4nbr = 76.7

Geometry checks from the agent record:

- supported: Faithful compilation of the proposed subspace: no invalid variants, no overlap/out-of-bounds diagnostics, no silent ablation
- supported: Mechanism geometry preserved: upper band + central empty gate + lower band topology remains intact
- supported: Champion-defining features preserved, including empty_cluster, horizontal_band usage, right-half placement, centerline/corridor intersection, and 2 DOFs
- supported: Local refinement remained diverse enough for a within-campaign family, not collapsed to near-duplicates
- challenged: Boundary cleanliness: 18/20 variants touch specimen edges, so the broadened envelopes appear too permissive near specimen boundaries
- challenged: Selected set quality on boundary avoidance is poor because all selected variants still have edge-contact warnings
- challenged: The intended 'no forced edge contact' spacing preference was not reliably achieved in practice
- challenged: Mean cluster count 3.3 suggests the family did not consistently realize the hoped-for low-cluster regime, though this is only a geometry proxy

Human-side FEM check for the cycle best:

- score `0.5667`, crack_surface_creation `1.0000`, residual_load_capacity `0.0688`, edge_artifact_score `0.1035`, instability_penalty `0.1000`
- largest_snap_nm `7.0000`, main_crack_cell_count `23`, surface_length_nm_total `286.1280`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v004.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: all 5 refinement variants were target_extension_reached and all had secondary_or_off_path_cell_count=0. The batch best is v000 at score 0.37503 with corridor_width=3 and x_shift=0. Compared with the prior within-campaign champion v008 from the earlier cycle (score 0.31830, corridor_width=3, x_shift=1), this batch shows a clear score increase, higher total_crack_surface, higher work_to_target_... | v000: corridor_width=3, x_shift=0, score=0.37503, total_crack_surface=0.56427, work_to_target_extension=0.04762, energy_balance_effective_75nm=0.31021, edge_...; v014: corridor_width=4, x_shift=0, score=0.36230, total_crack_surface=0.56427, work_to_target_extension=0.05185, energy_balance_effective_75nm=0.31959, edge_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first. In the current batch, v016 is best at score 0.37099 with corridor_width=3 and x_shift=0; v012 scores 0.35405 with the same DOFs; v009 scores 0.35297 with corridor_width=3 and x_shift=1; v019 scores 0.34595 with corridor_width=4 and x_shift=1; v010 is worst at 0.32379 with corridor_width=4 and x_shift=0. All 5 rows are target_extension_reached with secondary_or_off_path_cell_count=0 and edge_c... | v016: corridor_width=3, x_shift=0, score 0.37099, total_crack_surface 0.54248, work_to_target_extension 0.05619, energy_balance_effective_75nm 0.34883, insta...; v012: corridor_width=3, x_shift=0, score 0.35405, total_crack_surface 0.53377, work_to_target_extension 0.04706, energy_balance_effective_75nm 0.29642, insta... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: the current batch scores span 0.32590-0.56670. The best row is v004 (x_shift=0, corridor_width=3) with score 0.56670, total_crack_surface 1.0, energy_balance_effective_75nm 0.49963, work_to_target_extension 0.08729, edge_artifact_score 0.10352, residual_load_capacity 0.06877, instability_penalty 0.1, and crack activity bbox ix 4-18, iy 0-8 with 23 active/main-crack cells. The other four rows ... | v004: x_shift=0, corridor_width=3, score 0.56670, total_crack_surface 1.0, energy_balance_effective_75nm 0.49963, work_to_target_extension 0.08729, edge_arti...; v006: x_shift=0, corridor_width=4, score 0.33679, total_crack_surface 0.54466, energy_balance_effective_75nm 0.29984, work_to_target_extension 0.04606, edge_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s002`

- agent mechanism: Preserve the campaign mechanism: an upper horizontal band and lower horizontal band of phase-2 material separated by an explicit central empty gate near the right-half process zone. The local refinement hypothesis is that keeping the champion control topology and DOFs while slightly broadening the vertical overlap of the two bands around the crack corridor can preserve the champion's broad engagement route but give the harness more legal realizations that may reduce realization-sensitive functional fracture without removing the gate or switching mechanisms. This is a geometric hypothesis for later FEM testing, not a measured performance claim.
- cycle best FEM design: `upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52` with objective `0.5625`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only feedback supports that this recipe was compiled faithfully and largely preserves the intended braid-gate mechanism while maintaining useful diversity. All 20/20 variants are valid, the learning contract passed, and the proposal-memory diff shows no removed or silently replaced champion features. The intended topology—upper horizontal band, lower horizontal band, and explicit central empty gate near the right-half process zone—remains present at the family-definition level, with retained DOFs for x_shift and corridor_width. Diversity is adequate to good by family Hamming spread (mean 27.13, max 42), though there is one tight pair at min Hamming 8, so the subspace is not collapsed but does contain a small amount of local redundancy. The widened-band refinement appears realizable by the harness: no invalid variants, no wall warnings, and only one edge-touch warning across the family. Mechanism geometry is mostly supported by corridor occupancy and centerline engagement metrics, but some selected variants show fragmentation beyond the most ideal two-band-with-gate picture, with cluster counts up to 3 in the family and 2–3 among some selected variants. That does not...

Evidence the agent said it used:

- 20/20 valid variants; validity_rate = 1.0
- learning_contract_evaluation: contract_pass with reason 'No silent champion-feature removal detected.'
- proposal_memory_diff shows preserved_features identical to reference features and no removed_features
- mechanism_preservation_checks all passed
- family mean_pairwise_hamming = 27.13, max_pairwise_hamming = 42, min_pairwise_hamming = 8
- mean_cluster_count_4nbr = 1.55

Geometry checks from the agent record:

- supported: Faithful compilation of the proposed subspace: all variants valid with no overlap/out-of-bounds failures.
- supported: Champion mechanism features were preserved explicitly: upper band, lower band, central empty gate, near-right process-zone placement, retained x_shift and corridor_width DOFs.
- supported: No silent ablation or undeclared pattern replacement detected by proposal-memory diff or learning contract evaluation.
- supported: The family remained meaningfully diverse rather than collapsing to near-duplicates, based on substantial mean and max pairwise Hamming distances.
- challenged: The idealized clean two-band realization is not uniformly preserved in every instantiated variant, since cluster counts rise above 1 in several variants and up to 3 in the family.
- challenged: There is mild redundancy/local similarity in the sampled subspace, indicated by min pairwise Hamming distance of 8.
- challenged: One valid variant still touches a specimen edge, so edge clearance is not fully robust across the family.
- challenged: Some realizations may be more fragmented or patchy than the intended broad-band control geometry, especially variants like v002 with cluster_count_4nbr = 3.

Human-side FEM check for the cycle best:

- score `0.5625`, crack_surface_creation `0.6732`, residual_load_capacity `0.7224`, edge_artifact_score `0.3236`, instability_penalty `0.1000`
- largest_snap_nm `7.0000`, main_crack_cell_count `15`, surface_length_nm_total `272.6193`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v007.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first. Current batch scores are 0.35908-0.56253 across 5 rows. Batch best is v007 with x_shift=1 and corridor_width=4 at score 0.56253; batch worst is v000 with x_shift=0 and corridor_width=3 at 0.35908. v007 also has energy_balance_effective_75nm 0.46521, work_to_target_extension 0.10632, total_crack_surface 0.67320, residual_load_capacity 0.72238, edge_artifact_score 0.32362, instability_penalty 0... | v000: x_shift=0, corridor_width=3, score 0.35908, total_crack_surface 0.56427, work_to_target_extension 0.04720, energy_balance_effective_75nm 0.29747, edge_...; v007: x_shift=1, corridor_width=4, score 0.56253, total_crack_surface 0.67320, work_to_target_extension 0.10632, energy_balance_effective_75nm 0.46521, edge_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: in the current batch, v004 (x_shift=0, corridor_width=3) is best at score 0.46236; v015 (x_shift=1, corridor_width=4) is second at 0.45092; v011 (x_shift=1, corridor_width=4) scores 0.39325; v010 (x_shift=0, corridor_width=4) scores 0.36958; v017 (x_shift=1, corridor_width=3) is worst at 0.36371. All five rows are target_extension_reached and all have secondary_or_off_path_cell_count=0 with e... | v004: x_shift=0, corridor_width=3, score 0.46236, total_crack_surface 0.66667, work_to_target_extension 0.09333, energy_balance_effective_75nm 0.51272, insta...; v015: x_shift=1, corridor_width=4, score 0.45092, total_crack_surface 0.65359, work_to_target_extension 0.05765, energy_balance_effective_75nm 0.36894, insta... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: current batch scores span 0.38207 to 0.49912. Best is v006 (corridor_width=4, x_shift=0) at score 0.49912 with total_crack_surface 0.82135, work_to_target_extension 0.07716, energy_balance_effective_75nm 0.42008, edge_artifact_score 0.26525, instability_penalty 0.19048, phase2_cluster_count 1, residual_load_capacity 0.23022, and crack summary main_crack_cell_count 29 with main_crack_bbox ix 4... | v006: corridor_width=4, x_shift=0, score 0.49912, total_crack_surface 0.82135, work_to_target_extension 0.07716, energy_balance_effective_75nm 0.42008, edge_...; v019: corridor_width=4, x_shift=1, score 0.47179, total_crack_surface 0.65142, work_to_target_extension 0.07952, energy_balance_effective_75nm 0.41732, edge_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |


## Representative FEM Evidence

These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.

### Physics Evidence Scan

| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `upper_lower_braid_gate_process_zone_refinement_v004_tetris52` | `s001` | 0.5667 | 1.0000 | 0.0688 | 0.1035 | 7.0000 | 23 | 286.1280 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52` | `s002` | 0.5625 | 0.6732 | 0.7224 | 0.3236 | 7.0000 | 15 | 272.6193 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_v008_tetris52` | `s000` | 0.3183 | 0.4924 | 0.0000 | 0.4425 | 4.0000 | 15 | 208.9194 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52` | `s002` | 0.4991 | 0.8214 | 0.2302 | 0.2653 | 13.3333 | 29 | 335.9373 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52` | `s002` | 0.4807 | 0.8061 | 0.1161 | 0.2230 | 8.6667 | 23 | 260.9010 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52` | `s002` | 0.4718 | 0.6514 | 0.4181 | 0.3623 | 13.0000 | 14 | 268.2570 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52` | `s002` | 0.4700 | 0.7669 | 0.2188 | 0.2841 | 17.6667 | 26 | 309.3934 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_external_work.svg) |
| `upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52` | `s002` | 0.4624 | 0.6667 | 0.0520 | 0.3268 | 9.6667 | 25 | 267.9428 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_external_work.svg) |

### Representative Designs

### 1. `upper_lower_braid_gate_process_zone_refinement_v004_tetris52`

- reason: `cycle_best`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2`
- score: `0.5667`
- score terms: crack_surface_creation `1.0000`, residual_load_capacity `0.0688`, edge_artifact_score `0.1035`, instability_penalty `0.1000`, work_to_target_extension `0.0873`, energy_balance_effective_75nm `0.4996`
- FEM metrics: largest_snap_nm `7.0000`, final_to_peak_force_ratio `0.0174`
- crack summary: main_crack_cell_count `23`, active_cell_count `23`, edge_crack_cell_count `1`, surface_length_nm_total `286.1280`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v004.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....2...222.2......
.....2222222.22222..
.....2222....22222..
.....2.......2......
.....2..............
.....22222.22.2222..
.....22222.22.2222..
.....2..............
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v004.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s001_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v004_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 2. `upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52`

- reason: `cycle_best`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0`
- score: `0.5625`
- score terms: crack_surface_creation `0.6732`, residual_load_capacity `0.7224`, edge_artifact_score `0.3236`, instability_penalty `0.1000`, work_to_target_extension `0.1063`, energy_balance_effective_75nm `0.4652`
- FEM metrics: largest_snap_nm `7.0000`, final_to_peak_force_ratio `0.2690`
- crack summary: main_crack_cell_count `15`, active_cell_count `26`, edge_crack_cell_count `1`, surface_length_nm_total `272.6193`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v007.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
..............22....
......222.....22222.
......2222....22222.
.......222.....2222.
........22.....2222.
......222222222.222.
......2222222...2...
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v007.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v007_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 3. `upper_lower_braid_gate_process_zone_v008_tetris52`

- reason: `cycle_best`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0`
- score: `0.3183`
- score terms: crack_surface_creation `0.4924`, residual_load_capacity `0.0000`, edge_artifact_score `0.4425`, instability_penalty `0.0571`, work_to_target_extension `0.0411`, energy_balance_effective_75nm `0.2638`
- FEM metrics: largest_snap_nm `4.0000`, final_to_peak_force_ratio `0.0000`
- crack summary: main_crack_cell_count `15`, active_cell_count `15`, edge_crack_cell_count `1`, surface_length_nm_total `208.9194`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000/round_000/figures/upper_lower_braid_gate_process_zone_v008.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....222..22222.....
.....22222222.2222..
.....2222.....2222..
....................
.....2222....2......
.....222222.222222..
.....22.22222.......
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000/round_000/figures/upper_lower_braid_gate_process_zone_v008.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s000_fem_b0_r000_upper_lower_braid_gate_process_zone_v008_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 4. `upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2`
- score: `0.4991`
- score terms: crack_surface_creation `0.8214`, residual_load_capacity `0.2302`, edge_artifact_score `0.2653`, instability_penalty `0.1905`, work_to_target_extension `0.0772`, energy_balance_effective_75nm `0.4201`
- FEM metrics: largest_snap_nm `13.3333`, final_to_peak_force_ratio `0.0654`
- crack summary: main_crack_cell_count `29`, active_cell_count `29`, edge_crack_cell_count `1`, surface_length_nm_total `335.9373`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v006.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
........2...........
......222.....2222..
.....2222....22222..
.....2222....22222..
.....2222....22222..
.....22.22222222.2..
......22.....2222...
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v006.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v006_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 5. `upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0`
- score: `0.4807`
- score terms: crack_surface_creation `0.8061`, residual_load_capacity `0.1161`, edge_artifact_score `0.2230`, instability_penalty `0.1238`, work_to_target_extension `0.0666`, energy_balance_effective_75nm `0.3994`
- FEM metrics: largest_snap_nm `8.6667`, final_to_peak_force_ratio `0.0350`
- crack summary: main_crack_cell_count `23`, active_cell_count `23`, edge_crack_cell_count `1`, surface_length_nm_total `260.9010`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v001.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
......2..........22.
......2..2222222.22.
......2222....22222.
......22......2222..
......2222......222.
......222222.222222.
......22....222.....
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v001.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b0_r000_upper_lower_braid_gate_process_zone_refinement_v2_v001_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 6. `upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2`
- score: `0.4718`
- score terms: crack_surface_creation `0.6514`, residual_load_capacity `0.4181`, edge_artifact_score `0.3623`, instability_penalty `0.1857`, work_to_target_extension `0.0795`, energy_balance_effective_75nm `0.4173`
- FEM metrics: largest_snap_nm `13.0000`, final_to_peak_force_ratio `0.1301`
- crack summary: main_crack_cell_count `14`, active_cell_count `22`, edge_crack_cell_count `1`, surface_length_nm_total `268.2570`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v019.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
....................
......2222.....2222.
......2222....22222.
......2222....22222.
........2.....22....
......2222.22222222.
.......222222.2222..
............2.......
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v019.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v019_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 7. `upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2`
- score: `0.4700`
- score terms: crack_surface_creation `0.7669`, residual_load_capacity `0.2188`, edge_artifact_score `0.2841`, instability_penalty `0.2524`, work_to_target_extension `0.0778`, energy_balance_effective_75nm `0.4243`
- FEM metrics: largest_snap_nm `17.6667`, final_to_peak_force_ratio `0.0619`
- crack summary: main_crack_cell_count `26`, active_cell_count `26`, edge_crack_cell_count `1`, surface_length_nm_total `309.3934`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v009.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
........2...........
......2222222.222...
......2222....22222.
......2222....2222..
......2222......222.
......222.222222222.
......2.....2222....
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v009.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b2_r000_upper_lower_braid_gate_process_zone_refinement_v2_v009_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 8. `upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1`
- score: `0.4624`
- score terms: crack_surface_creation `0.6667`, residual_load_capacity `0.0520`, edge_artifact_score `0.3268`, instability_penalty `0.1381`, work_to_target_extension `0.0933`, energy_balance_effective_75nm `0.5127`
- FEM metrics: largest_snap_nm `9.6667`, final_to_peak_force_ratio `0.0129`
- crack summary: main_crack_cell_count `25`, active_cell_count `25`, edge_crack_cell_count `1`, surface_length_nm_total `267.9428`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v004.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
............22......
.......222222222....
.....2222....22222..
.....2222....2222...
.....2222......222..
.....22222.2222222..
.....222...22.......
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002/round_000/figures/upper_lower_braid_gate_process_zone_refinement_v2_v004.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c004_s002_fem_b1_r000_upper_lower_braid_gate_process_zone_refinement_v2_v004_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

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
- campaign state: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c004/campaign_state.json`
- campaign memory: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c004/campaign_memory.json`
- backend runs: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/backend_runs`
- FEM episodes: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes`
