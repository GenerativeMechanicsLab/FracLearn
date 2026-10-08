# Tetris-52 Campaign Human Audit: c005

This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.

- artifact role: `human_audit`
- audience: `human`
- can feed agent: `false`
- run id: `tetris52_paper_v2_learning_contract_gpt54_v2`
- knowledge condition: `random_cluster_v1`
- system goal: `full_score` / primary metric `score`
- campaign id: `c005`

## Executive Readout

- Best observed cycle: `s002`
- Best design: `interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52`
- Best objective: `0.5395`
- Campaign status: `improved`
- Evaluated designs: `45`

## Cycle Trajectory

| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `s000` | 20/20 | 15 | 0.5020 | 0.4231 | 0.3482 | 0.5020 | `interior_diagonal_shear_fuse_v013_tetris52` | `contract_pass` | `False` | `` |
| `s001` | 20/20 | 15 | 0.5179 | 0.3876 | 0.3154 | 0.5179 | `interior_diagonal_shear_fuse_control_refinement_v005_tetris52` | `contract_pass` | `True` | `` |
| `s002` | 20/20 | 15 | 0.5395 | 0.4218 | 0.3667 | 0.5395 | `interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52` | `contract_pass` | `True` | `` |

## Agent Mechanism And Geometry

| cycle | family | mechanism hypothesis | regions | DOFs | backend report |
|---|---|---|---|---|---|
| `s000` | `interior_diagonal_shear_fuse` | Test a new mechanism distinct from the prior centered midspan stagger, dual-flank protected channel, terminal right hook, left-entry ladder, and upper/lower split-band gate families: a single broad interior diagonal-chain phase-2 zone crossing the specimen ... | diagonal_shear_chain:diagonal_chain budget=13 x=[3, 16] y=[1, 7]<br>mid_chain_notch:empty_cluster budget=0 x=[8, 10] y=[3, 5] | chain_x_recentering=[-1, 0, 1]<br>notch_width_tuning=[2, 3] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000/round_000/report.md) |
| `s001` | `interior_diagonal_shear_fuse_control_refinement` | Preserve the campaign mechanism: a single interior diagonal phase-2 chain crossing the central crack corridor, interrupted by a small interior empty notch near midspan. The local hypothesis for this refinement is that keeping the centered narrow-notch contr... | diagonal_shear_chain:diagonal_chain budget=13 x=[2, 17] y=[1, 8]<br>mid_chain_notch:empty_cluster budget=0 x=[8, 11] y=[3, 5] | chain_x_recentering=[-1, 0, 1]<br>notch_width_tuning=[2, 3] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001/round_000/report.md) |
| `s002` | `interior_diagonal_shear_fuse_control_refinement_v2` | Preserve the campaign mechanism: a single interior diagonal phase-2 chain crossing the central crack corridor, interrupted by a compact interior empty notch near midspan. The local refinement hypothesis is that the current champion branch can be replayed an... | diagonal_shear_chain:diagonal_chain budget=13 x=[3, 18] y=[1, 8]<br>mid_chain_notch:empty_cluster budget=0 x=[8, 11] y=[2, 5] | chain_x_recentering=[0, 1]<br>notch_width_tuning=[2, 3] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/report.md) |

## Learning-Contract Checks

| cycle | verdict | preserve/replay | warnings | removed important features | reasons |
|---|---|---|---:|---|---|
| `s000` | `contract_pass` | `False` | 0 | `` | No prior learning contract is available for this first cycle. |
| `s001` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |
| `s002` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |

## Agent Reasoning History Checked Against FEM Evidence

This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.

### Cycle `s000`

- agent mechanism: Test a new mechanism distinct from the prior centered midspan stagger, dual-flank protected channel, terminal right hook, left-entry ladder, and upper/lower split-band gate families: a single broad interior diagonal-chain phase-2 zone crossing the specimen from lower-left interior toward upper-right interior, paired with a small empty interior notch near the chain midpoint. The hypothesis is that an oblique connected-or-near-connected toughened path can force the main crack to reorient across the corridor instead of meeting a vertical wall, while the local empty notch prevents the chain from acting as one uninterrupted barrier and instead creates a shear-fuse style handoff between upstream and downstream engagement segments. Expected crack-path signature for later FEM testing: an on-path diagonalized main crack with one or two directional changes near the notch, rather than a centered...
- cycle best FEM design: `interior_diagonal_shear_fuse_v013_tetris52` with objective `0.5020`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only evidence supports that the proposed interior_diagonal_shear_fuse subspace was compiled faithfully and is ready for later testing as a distinct geometric family, but only at the level of constructibility and mechanism-preserving morphology. All 20/20 variants are valid, no edge or wall warnings were triggered, declared DOFs are present, and the family remains interior with nonempty diagonal-chain plus notch regions. Diversity is adequate to good overall: mean pairwise Hamming is 26.37, max is 50, and the selected set spans relatively different instances, though a few family members are somewhat close (minimum pairwise Hamming 8), so the subspace is not maximally separated. The intended mechanism geometry is mostly preserved: variants consistently occupy the crack corridor and centerline while avoiding boundaries, and the family-level mean cluster count of 1.4 indicates mostly connected or near-connected chains with some notch-induced segmentation, which is consistent with the stated diagonal-chain plus local-fuse concept. What is not established by this feedback is whether the notch truly stages engagement or whether diagonal redirection will occur in fracture; ...

Evidence the agent said it used:

- 20/20 valid variants; validity_rate = 1.0
- edge_warning_count = 0 and wall_warning_count = 0
- mechanism_preservation_checks all passed: all_selected_variants_valid, design_subspace_or_regions_not_empty, design_dofs_available
- family metrics: mean_pairwise_hamming = 26.37, min_pairwise_hamming = 8, max_pairwise_hamming = 50
- family metrics: mean_cluster_count_4nbr = 1.4
- family metrics: mean_interface_edges_4nbr = 54.0

Geometry checks from the agent record:

- supported: Faithful compilation of the declared subspace: the family includes the intended diagonal_chain primary region and mid_chain_notch empty region with the declared DOFs available.
- supported: Mechanism class is clearly distinct from the removed prior families at the geometry-description level: interior oblique chain plus local notch, not centered wall, dual-flank, hook, ladder, or split-band.
- supported: Interior-only placement is well preserved: zero edge-contact warnings and zero edge phase-2 counts across the family support the intended avoidance of edge-mediated geometry.
- supported: The family robustly intersects the intended interaction zone: all variants place substantial phase-2 material in the crack corridor (21-27 cells in y3-y5) and on the centerline (7-11 cells), so the mechanism remains on-path rather than drifting off target.
- challenged: The geometry proxy does not prove the mechanistic claim that the notch produces staged handoff or smoother redistribution; it only shows the notch-bearing geometry was instantiated.
- challenged: The feedback does not verify actual diagonal crack reorientation, stable crack growth, load-drop-and-reload behavior, or any fracture-performance term.
- challenged: Minimum pairwise Hamming of 8 shows a few variants are fairly similar, so diversity is adequate but not uniformly broad across all pairs.
- challenged: Longest horizontal runs of 7-9 suggest some local barrier-like stretches may still exist within the diagonal family; geometry alone cannot tell whether these are benign or whether some variants may act too wall-like.

Human-side FEM check for the cycle best:

- score `0.5020`, crack_surface_creation `0.7800`, residual_load_capacity `0.3033`, edge_artifact_score `0.2793`, instability_penalty `0.1857`
- largest_snap_nm `13.0000`, main_crack_cell_count `30`, surface_length_nm_total `323.6942`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000/round_000/figures/interior_diagonal_shear_fuse_v013.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence first: in this first interior_diagonal_shear_fuse batch, the best observed design is v007 at score 0.47762, but it failed by functional_bypass_fracture with target_progress 0.42619 and secondary_or_off_path_cell_count 14. The best clean/on-path row is v009 at 0.47035, which reached target extension with off_path_penalty 0 and secondary_or_off_path_cell_count 0, but it remains below v007 and below all prov... | v007: x_shift=0, corridor_width=2, score=0.47762, failure_mode=functional_bypass_fracture, target_progress=0.42619, off_path_penalty=0.54783, secondary_or_of...; v009: x_shift=-1, corridor_width=3, score=0.47035, failure_mode=target_extension_reached, target_progress=1.0, off_path_penalty=0.0, secondary_or_off_path_ce... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: this batch evaluated 5 interior_diagonal_shear_fuse variants, all target-reaching and all off-path-free with secondary_or_off_path_cell_count=0. Batch best is v013 at score 0.50199 with x_shift=0, corridor_width=2, phase2_cluster_count=2, edge_artifact_score 0.27933, energy_balance_effective_75nm 0.42081, total_crack_surface 0.77996, work_to_target_extension 0.07723, and residual_load_capacit... | v013: score 0.50199; failure_mode target_extension_reached; x_shift=0; corridor_width=2; phase2_cluster_count=2; edge_artifact_score 0.27933; energy_balance_...; v011: score 0.49375; failure_mode target_extension_reached; x_shift=1; corridor_width=3; phase2_cluster_count=1; edge_artifact_score 0.27174; energy_balance_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence first: this batch scored 0.34817-0.46767, with best row interior_diagonal_shear_fuse_v001 at score 0.46767. Using the within-cycle cumulative record, the fixed-subspace champion remains v013 at 0.50199, so the current batch did not improve the subspace. All five current rows were target-reaching and off-path-free, but none approached the leading campaign/global champions from memory. Relative to the globa... | Current batch best: interior_diagonal_shear_fuse_v001, x_shift=0, corridor_width=2, score=0.46767, target_extension_reached, off_path secondary cells=0, phas...; Current batch second: interior_diagonal_shear_fuse_v002, x_shift=1, corridor_width=2, score=0.41154, target_extension_reached, off_path secondary cells=0, ph... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s001`

- agent mechanism: Preserve the campaign mechanism: a single interior diagonal phase-2 chain crossing the central crack corridor, interrupted by a small interior empty notch near midspan. The local hypothesis for this refinement is that keeping the centered narrow-notch control while slightly broadening the usable diagonal envelope can reduce realization sensitivity without changing the mechanism class. A later FEM campaign could test whether the preserved centered diagonal-chain-plus-notch topology maintains clean on-path interaction while improving score-related terms through more repeatable diagonal engagement and fewer edge-artifact-prone realizations.
- cycle best FEM design: `interior_diagonal_shear_fuse_control_refinement_v005_tetris52` with objective `0.5179`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> Geometry-only feedback supports that this refinement was compiled faithfully and preserved the intended mechanism class: all 20/20 variants are valid, the two-region topology remains intact, and the learning-contract check reports no silent champion-feature removal. Diversity is also adequate-to-strong for a local refinement subspace, with mean pairwise Hamming 31.13, max 56, and minimum 14, so the family did not collapse to near-duplicates. The main geometric weakness is not validity or mechanism drift but boundary proximity: all 20 valid variants trigger edge-contact warnings, which undermines the stated goal of reducing realization sensitivity and avoiding edge-artifact-prone realizations. The diagonal-chain-plus-interior-notch geometry appears preserved, but the broadened envelope seems to have been pushed far enough that edge touching became universal. Cluster behavior is mostly consistent with the intended single chain plus notch interruption, since mean phase-2 cluster count is 2.0, but a few variants deviate toward over-connection or fragmentation (e.g., one 1-cluster case and one 3-cluster case), so tighter control of the chain/notch balance would help. Overall: mechani...

Evidence the agent said it used:

- All_selected_variants_valid = true
- Family validity_rate = 1.0 with 20/20 valid variants
- Learning contract verdict = contract_pass
- Proposal memory diff: no removed features; preserved diagonal_chain + empty_cluster feature set matches reference family
- Mechanism preservation checks passed: variants valid, subspace non-empty, DOFs available
- Family mean_pairwise_hamming = 31.1263, min_pairwise_hamming = 14, max_pairwise_hamming = 56

Geometry checks from the agent record:

- supported: The proposed local refinement compiled cleanly with no invalid variants or repair-needed failures.
- supported: The declared mechanism geometry was preserved: single diagonal material region plus explicit interior empty notch remained present in the family definition and passed contract checks.
- supported: The control-state subspace was retained rather than silently ablated; x_shift and corridor_width DOFs remained available.
- supported: The family remained meaningfully diverse rather than collapsing to copies, as shown by substantial pairwise Hamming spread.
- challenged: The broadened envelope did not remove edge sensitivity geometrically; every valid variant touched specimen edges.
- challenged: Because edge touching is universal, the refinement does not yet support the stated geometry-side goal of fewer edge-artifact-prone realizations.
- challenged: A small number of variants show topology drift in connectivity count (1-cluster or 3-cluster), indicating the broadened chain/notch envelope still allows over-merged or over-fragmented realizations.
- challenged: Some variants have low centerline engagement relative to the intended centered control geometry (e.g., v017 centerline_phase2_count = 3), suggesting the local envelope may be too permissive around weaker realizations.

Human-side FEM check for the cycle best:

- score `0.5179`, crack_surface_creation `0.8431`, residual_load_capacity `0.1704`, edge_artifact_score `0.2584`, instability_penalty `0.2048`
- largest_snap_nm `14.3333`, main_crack_cell_count `32`, surface_length_nm_total `342.8537`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v005.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence first: this control_refinement batch evaluated five clean, target-reaching rows with secondary_or_off_path_cell_count=0 in every case. Batch best is interior_diagonal_shear_fuse_control_refinement_v017 at score 0.42837 with x_shift=1 and corridor_width=3. The exact/nearest champion replay in this batch, v013 with x_shift=0 and corridor_width=2, scored only 0.38206, so this batch did not reproduce the prio... | v017: x_shift=1, corridor_width=3, score=0.42837, failure_mode=target_extension_reached, off_path_penalty=0.0, secondary_or_off_path_cell_count=0, total_crac...; v009: x_shift=-1, corridor_width=3, score=0.40959, failure_mode=target_extension_reached, off_path_penalty=0.0, secondary_or_off_path_cell_count=0, total_cra... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence first: in the current fixed subspace, batch b1 contains a new within-cycle champion, interior_diagonal_shear_fuse_control_refinement_v005, at score 0.51790 with x_shift=1 and corridor_width=3. It is clean/on-path: target_extension_reached, off_path secondary cells=0, edge_crack_cell_count=1, active_cell_count=32, total_crack_surface=0.84314, energy_balance_effective_75nm=0.47876, work_to_target_extension=... | Current batch best / current within-cycle champion: interior_diagonal_shear_fuse_control_refinement_v005, x_shift=1, corridor_width=3, score=0.51790, failure...; Current batch second: interior_diagonal_shear_fuse_control_refinement_v014, x_shift=1, corridor_width=2, score=0.37139, failure_mode=target_extension_reached... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence first: in the current batch, all 5 rows were clean target-reaching cases with secondary_or_off_path_cell_count=0, but the batch best was only v007 at score 0.44556. Using the provided within-cycle observation state for this fixed subspace, the cumulative champion remains v005 at 0.51790 with x_shift=1 and corridor_width=3, so the present batch did not improve the subspace and did not overturn the cycle ch... | Current batch best v007: x_shift=0, corridor_width=2, score=0.44556, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, total_crack_s...; Current batch second v004: x_shift=0, corridor_width=3, score=0.38787, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, total_crack... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s002`

- agent mechanism: Preserve the campaign mechanism: a single interior diagonal phase-2 chain crossing the central crack corridor, interrupted by a compact interior empty notch near midspan. The local refinement hypothesis is that the current champion branch can be replayed and stress-tested by keeping the diagonal chain broad and right-biased while using the notch width as the main local perturbation and x recentering as a modest comparator. A later FEM campaign could test whether this preserved chain-plus-notch geometry continues to promote clean on-path crack interaction with high crack-surface creation while reducing realization sensitivity and avoiding the left-shifted edge-artifact failure seen in weak cases.
- cycle best FEM design: `interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52` with objective `0.5395`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only feedback supports that this subspace was compiled faithfully and preserved the intended mechanism geometry, but it also shows a family-wide edge-contact issue that weakens the claim that the chain is sufficiently interior/right-biased in realized variants. All 20/20 variants are valid, the learning contract passes with no silent champion-feature removal, and the preserved feature set exactly matches the reference mechanism class: one diagonal_chain plus one compact empty_cluster notch, intersecting the center corridor. Diversity is acceptable-to-strong at the family level (mean pairwise Hamming 26.67, max 50), so the refinement did not collapse into near-duplicates, although the minimum pairwise Hamming of 8 shows a few close neighbors. Mechanism geometry is mostly consistent: mean cluster count is ~2.05, most variants have exactly 2 phase-2 clusters, corridor occupancy stays high (18-26 cells in y3-y5), and centerline counts remain substantial (5-11), which is consistent with preserving the chain-plus-notch interaction zone rather than switching topologies. However, every valid variant triggers edge_contact_warning, with 20 edge-touching variants total. That i...

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- Learning contract verdict = contract_pass with reason: no silent champion-feature removal detected
- Proposal memory diff shows current_features and reference_features match; no removed_features or changed patterns
- Mechanism preservation checks all passed: valid variants, non-empty regions, DOFs available
- Family mean pairwise Hamming = 26.67, max pairwise Hamming = 50, min pairwise Hamming = 8
- Mean cluster count (4-neighbor) = 2.05

Geometry checks from the agent record:

- supported: Subspace compiled faithfully: no invalid variants, no overlap/out-of-bounds failures, no missing DOFs
- supported: Mechanism preservation is strong: diagonal chain plus interior notch topology was retained without silent ablation
- supported: Region recipe remained within the declared mechanism family; no pattern replacement or feature loss detected
- supported: Diversity was preserved rather than collapsing: moderate mean Hamming with high maximum separation
- challenged: The intended 'interior' realization was not achieved cleanly: all 20 valid variants touch specimen edges
- challenged: The proposed right-biased inward shift did not eliminate edge-contact risk at the family level
- challenged: A few variants are too similar geometrically (min pairwise Hamming = 8), indicating some local redundancy within the 20-design set
- challenged: One variant (v018) departs from the dominant two-cluster structure with 3 clusters, suggesting occasional fragmentation of the preserved path

Human-side FEM check for the cycle best:

- score `0.5395`, crack_surface_creation `0.7277`, residual_load_capacity `0.6317`, edge_artifact_score `0.2994`, instability_penalty `0.1714`
- largest_snap_nm `12.0000`, main_crack_cell_count `26`, surface_length_nm_total `302.1054`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v007.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence first: this batch evaluated five interior_diagonal_shear_fuse_control_refinement_v2 variants. The highest score is v005 at 0.52114 with x_shift=1 and corridor_width=2, but it failed by functional_bypass_fracture with target_progress 0.28333, off_path_penalty 0.74447, and 25 secondary/off-path cells despite strong fracture-related terms (total_crack_surface 0.88671, energy_balance 0.51522, work_to_target_e... | v005: x_shift=1, corridor_width=2, score=0.52114, failure_mode=functional_bypass_fracture, target_progress=0.28333, off_path_penalty=0.74447, secondary_or_of...; v000: x_shift=0, corridor_width=2, score=0.49224, failure_mode=target_extension_reached, target_progress=1.0, off_path_penalty=0.0, secondary_or_off_path_cel... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence first: the current batch b1 in the fixed subspace scored 0.37393 to 0.51036, with best row interior_diagonal_shear_fuse_control_refinement_v2_v012 at score 0.51036 using x_shift=0 and corridor_width=2. All 5 rows were clean target-reaching cases with secondary_or_off_path_cell_count=0 and edge_crack_cell_count=1. Using the provided within_cycle_observation_state, the cumulative subspace champion remains b... | v012: x_shift=0, corridor_width=2, score=0.51036, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, edge_crack_cell_count=1, active_...; v017: x_shift=1, corridor_width=2, score=0.40483, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, edge_crack_cell_count=1, active_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence first: the current batch best is interior_diagonal_shear_fuse_control_refinement_v2_v007 at score 0.53946 with x_shift=1 and corridor_width=3, target_extension_reached, secondary_or_off_path_cell_count=0, total_crack_surface=0.72767, energy_balance_effective_75nm=0.43041, work_to_target_extension=0.08872, edge_artifact_score=0.29940, instability_penalty=0.17143, and residual_load_capacity=0.63166. All fiv... | Current batch best v007: x_shift=1, corridor_width=3, score=0.53946, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, active_cell_c...; Current batch second v016: x_shift=0, corridor_width=2, score=0.39825, failure_mode=target_extension_reached, secondary_or_off_path_cell_count=0, active_cell... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |


## Representative FEM Evidence

These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.

### Physics Evidence Scan

| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52` | `s002` | 0.5395 | 0.7277 | 0.6317 | 0.2994 | 12.0000 | 26 | 302.1054 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg) |
| `interior_diagonal_shear_fuse_control_refinement_v005_tetris52` | `s001` | 0.5179 | 0.8431 | 0.1704 | 0.2584 | 14.3333 | 32 | 342.8537 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_external_work.svg) |
| `interior_diagonal_shear_fuse_v013_tetris52` | `s000` | 0.5020 | 0.7800 | 0.3033 | 0.2793 | 13.0000 | 30 | 323.6942 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_external_work.svg) |
| `interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52` | `s002` | 0.5211 | 0.8867 | 0.1762 | 0.2457 | 9.6667 | 9 | 361.2030 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_external_work.svg) |
| `interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52` | `s002` | 0.5104 | 0.6710 | 0.6875 | 0.3247 | 11.0000 | 24 | 275.1843 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_external_work.svg) |

### Representative Designs

### 1. `interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52`

- reason: `cycle_best`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2`
- score: `0.5395`
- score terms: crack_surface_creation `0.7277`, residual_load_capacity `0.6317`, edge_artifact_score `0.2994`, instability_penalty `0.1714`, work_to_target_extension `0.0887`, energy_balance_effective_75nm `0.4304`
- FEM metrics: largest_snap_nm `12.0000`, final_to_peak_force_ratio `0.2407`
- crack summary: main_crack_cell_count `26`, active_cell_count `26`, edge_crack_cell_count `1`, surface_length_nm_total `302.1054`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v007.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.....22.............
....222222..........
....222222...22.....
....222.22...22.2...
.........2...222222.
...........222222222
...........22222222.
..............222.2.
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v007.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b2_r000_interior_diagonal_shear_fuse_control_refinement_v2_v007_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 2. `interior_diagonal_shear_fuse_control_refinement_v005_tetris52`

- reason: `cycle_best`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1`
- score: `0.5179`
- score terms: crack_surface_creation `0.8431`, residual_load_capacity `0.1704`, edge_artifact_score `0.2584`, instability_penalty `0.2048`, work_to_target_extension `0.0877`, energy_balance_effective_75nm `0.4788`
- FEM metrics: largest_snap_nm `14.3333`, final_to_peak_force_ratio `0.0416`
- crack summary: main_crack_cell_count `32`, active_cell_count `32`, edge_crack_cell_count `1`, surface_length_nm_total `342.8537`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v005.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...2222.............
...2222.2...........
...222222...........
...222222....222....
.......22....222.2..
........2.22222222..
..........2222.2222.
............22.222..
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v005.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s001_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v005_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 3. `interior_diagonal_shear_fuse_v013_tetris52`

- reason: `cycle_best`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1`
- score: `0.5020`
- score terms: crack_surface_creation `0.7800`, residual_load_capacity `0.3033`, edge_artifact_score `0.2793`, instability_penalty `0.1857`, work_to_target_extension `0.0772`, energy_balance_effective_75nm `0.4208`
- FEM metrics: largest_snap_nm `13.0000`, final_to_peak_force_ratio `0.0890`
- crack summary: main_crack_cell_count `30`, active_cell_count `30`, edge_crack_cell_count `1`, surface_length_nm_total `323.6942`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000/round_000/figures/interior_diagonal_shear_fuse_v013.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...2222222..........
...222222...2.......
...22222..2222......
....2222..22222.....
......22..222222....
..........222222....
...........222222...
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000/round_000/figures/interior_diagonal_shear_fuse_v013.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s000_fem_b1_r000_interior_diagonal_shear_fuse_v013_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 4. `interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0`
- score: `0.5211`
- score terms: crack_surface_creation `0.8867`, residual_load_capacity `0.1762`, edge_artifact_score `0.2457`, instability_penalty `0.1381`, work_to_target_extension `0.0977`, energy_balance_effective_75nm `0.5152`
- FEM metrics: largest_snap_nm `9.6667`, final_to_peak_force_ratio `0.0452`
- crack summary: main_crack_cell_count `9`, active_cell_count `34`, edge_crack_cell_count `1`, surface_length_nm_total `361.2030`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v005.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
....2222............
....2222.2..22......
....222222..222.....
....222222..222.....
........22..22222.2.
.........2..2.22222.
..............2.2222
................222.
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v005.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b0_r000_interior_diagonal_shear_fuse_control_refinement_v2_v005_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 5. `interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1`
- score: `0.5104`
- score terms: crack_surface_creation `0.6710`, residual_load_capacity `0.6875`, edge_artifact_score `0.3247`, instability_penalty `0.1571`, work_to_target_extension `0.0808`, energy_balance_effective_75nm `0.3746`
- FEM metrics: largest_snap_nm `11.0000`, final_to_peak_force_ratio `0.3304`
- crack summary: main_crack_cell_count `24`, active_cell_count `24`, edge_crack_cell_count `1`, surface_length_nm_total `275.1843`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v012.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
...222222...........
....22222...2.......
...222222..222......
.......22..2222.....
........2..2222.....
...........2222222..
............2222222.
.............222222.
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002/round_000/figures/interior_diagonal_shear_fuse_control_refinement_v2_v012.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c005_s002_fem_b1_r000_interior_diagonal_shear_fuse_control_refinement_v2_v012_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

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
- campaign state: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c005/campaign_state.json`
- campaign memory: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c005/campaign_memory.json`
- backend runs: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/backend_runs`
- FEM episodes: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes`
