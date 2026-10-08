# Tetris-52 Campaign Human Audit: c002

This report is a human audit artifact. It is for monitoring and debugging the agent ecosystem, and must not be loaded into agent memory.

- artifact role: `human_audit`
- audience: `human`
- can feed agent: `false`
- run id: `tetris52_paper_v2_learning_contract_gpt54_v2`
- knowledge condition: `random_cluster_v1`
- system goal: `full_score` / primary metric `score`
- campaign id: `c002`

## Executive Readout

- Best observed cycle: `s001`
- Best design: `terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52`
- Best objective: `0.5916`
- Campaign status: `improved`
- Evaluated designs: `45`

## Cycle Trajectory

| cycle | compiled valid | evaluated | best objective | mean objective | worst objective | best full score | best design | contract | champion preserved/replayed | stop |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `s000` | 20/20 | 15 | 0.5272 | 0.4712 | 0.4332 | 0.5272 | `terminal_right_hook_process_zone_v017_tetris52` | `contract_pass` | `False` | `` |
| `s001` | 20/20 | 15 | 0.5916 | 0.4655 | 0.3945 | 0.5916 | `terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52` | `contract_pass` | `True` | `` |
| `s002` | 20/20 | 15 | 0.5902 | 0.4590 | 0.3761 | 0.5902 | `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52` | `contract_pass` | `True` | `` |

## Agent Mechanism And Geometry

| cycle | family | mechanism hypothesis | regions | DOFs | backend report |
|---|---|---|---|---|---|
| `s000` | `terminal_right_hook_process_zone` | A late-stage right-biased interior process zone, shaped as a diagonal chain and separated from the far-left entry side, may delay strong crack-material interaction until after the crack has committed to the main path, then force a hooked upward/downward tur... | right_terminal_hook_zone:diagonal_chain budget=13 x=[9, 17] y=[1, 7] | hook_zone_x_recentering=[-1, 0, 1]<br>hook_zone_density_tuning=[-1, 0, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000/round_000/report.md) |
| `s001` | `terminal_right_hook_process_zone_right_exit_recenter_band` | Preserve the campaign mechanism as a single-cluster right-interior diagonal-chain process zone that intersects the center crack corridor and stays near the right exit. Relative to the current champion recipe, widen the admissible right-exit region slightly ... | right_terminal_hook_zone:diagonal_chain budget=13 x=[8, 18] y=[1, 8] | hook_zone_x_recentering=[0, 1]<br>hook_zone_density_tuning=[-1, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/report.md) |
| `s002` | `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup` | Preserve the single-cluster right-exit diagonal-chain mechanism and the champion's right-shifted, less-dense operating point, but broaden the admissible hook zone slightly left/down to keep centerline and crack-corridor engagement while giving the harness m... | right_terminal_hook_zone:diagonal_chain budget=13 x=[7, 18] y=[1, 8] | hook_zone_x_recentering=[0, 1]<br>hook_zone_density_tuning=[-1, 1] | [report](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/report.md) |

## Learning-Contract Checks

| cycle | verdict | preserve/replay | warnings | removed important features | reasons |
|---|---|---|---:|---|---|
| `s000` | `contract_pass` | `False` | 0 | `` | No prior learning contract is available for this first cycle. |
| `s001` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |
| `s002` | `contract_pass` | `True` | 0 | `` | No silent champion-feature removal detected. |

## Agent Reasoning History Checked Against FEM Evidence

This section follows what the agent recorded at each cycle and batch, then places the relevant FEM evidence next to that reasoning. It is a human audit of the reasoning path, not an agent-facing memory artifact.

### Cycle `s000`

- agent mechanism: A late-stage right-biased interior process zone, shaped as a diagonal chain and separated from the far-left entry side, may delay strong crack-material interaction until after the crack has committed to the main path, then force a hooked upward/downward turn near the downstream half of the specimen. This is intentionally distinct from c000's centered midspan interception and c001's symmetric dual-flank channeling. The hypothesis is that downstream asymmetric engagement can increase crack-path length and local reorientation without relying on a centered staggered obstacle or a protected empty central corridor. Expected crack-path signature: relatively clean early advance through the left/mid interior followed by a downstream kinked or hooked main crack through the right-half material chain, with little off-path branching. Expected stress/load-history signature: less early shielding tha...
- cycle best FEM design: `terminal_right_hook_process_zone_v017_tetris52` with objective `0.5272`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only evidence supports that the proposed family was compiled faithfully as a distinct, constructible single-region right-half mechanism subspace, with strong validity and acceptable diversity. All 20/20 variants are valid, no edge or wall warnings occurred, and every variant forms one connected 4-neighbor cluster, which is consistent with preserving the intended organized single-zone mechanism rather than fragmenting into unrelated motifs. Proposal-memory diff also confirms the intended new features were actually present: one material region, diagonal-chain pattern, right-side localization, centerline/corridor intersection, and the declared DOFs x_shift and density_bias. Diversity is present but somewhat compressed in places: mean pairwise Hamming is 17.8 and max is 36, but minimum pairwise Hamming falls to 4, so some variants are near-duplicates geometrically. The selected set is reasonably spread, with especially diverse members v000, v014, v019 and more moderate-contrast v007, v008. Geometry evidence does not prove the claimed late-stage hook behavior, progressive engagement, crack cleanliness, or any fracture benefit; it only shows the family retained the intend...

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- edge_warning_count = 0 and wall_warning_count = 0
- mean_cluster_count_4nbr = 1.0 across family
- proposal_memory_diff added features include near_right_exit, pattern:diagonal_chain, region_count:1, uses_diagonal_chain, x_shift, density_bias
- mechanism preservation checks all passed
- mean_pairwise_hamming = 17.8, max_pairwise_hamming = 36, min_pairwise_hamming = 4

Geometry checks from the agent record:

- supported: Faithful compilation of the declared subspace: one broad right-half region with diagonal-chain organization was actually realized.
- supported: Constructibility/readiness is strong: no invalids, no edge contacts, no wall-like failures.
- supported: Mechanism coherence was preserved: every variant remains a single connected 4-neighbor cluster, matching the intended single organized process-zone motif.
- supported: The family remains meaningfully distinct at the recipe level from prior centered or bilateral concepts, with proposal-memory diff showing explicit downstream/right-half and diagonal-chain features.
- challenged: Geometry proxy cannot verify the claimed late-stage crack hook, delayed engagement, reduced off-path cracking, stable crack growth, or any score improvement.
- challenged: The evidence does not directly demonstrate that the realized connected shapes look diagonally progressive rather than partially compacted masses; the proxy confirms pattern assignment and connectedness more than visual chain quality.
- challenged: Diversity is not maximally clean because some family members are very close (min pairwise Hamming = 4), suggesting partial redundancy in the enumerated set.
- challenged: The narrow spread in centerline and corridor occupancy (8-9 and 24-27) suggests the family may explore density/placement only modestly, so the DOF envelope may be conservative.

Human-side FEM check for the cycle best:

- score `0.5272`, crack_surface_creation `0.8322`, residual_load_capacity `0.1060`, edge_artifact_score `0.2618`, instability_penalty `0.0429`
- largest_snap_nm `3.0000`, main_crack_cell_count `6`, surface_length_nm_total `336.7309`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000/round_000/figures/terminal_right_hook_process_zone_v017.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: five terminal_right_hook_process_zone variants were scored. The within-cycle best was v017 (x_shift=1, density_bias=1) with score 0.52715, total_crack_surface 0.83224, energy_balance_effective_75nm 0.43799, edge_artifact_score 0.26178, instability_penalty 0.04286, residual_load_capacity 0.10599, phase2_cluster_count 1, but failure_mode functional_bypass_fracture with off_path_penalty 0.74869 ... | v017: x_shift=1, density_bias=1; score 0.52715; failure_mode=functional_bypass_fracture; total_crack_surface 0.83224; energy_balance_effective_75nm 0.43799; ...; v000: x_shift=-1, density_bias=-1; score 0.47880; failure_mode=functional_bypass_fracture; total_crack_surface 0.71678; energy_balance_effective_75nm 0.42635... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence first: this batch evaluated 5 terminal_right_hook_process_zone variants. The best in this batch was v010 at score 0.49277, but the within-cycle champion remains earlier-batch v017 at 0.52715. Both current-batch bypass cases occurred with secondary_or_off_path_cell_count > 0 (v005: 11; v015: 15) and both were classified functional_bypass_fracture. All observed variants kept phase2_cluster_count=1, so the s... | Within-cycle champion terminal_right_hook_process_zone_v017 (earlier batch b0): score 0.52715; x_shift=1, density_bias=1; phase2_cluster_count=1; edge_artifa...; Current batch best terminal_right_hook_process_zone_v010: score 0.49277; x_shift=0, density_bias=-1; target_extension_reached; secondary_or_off_path_cell_cou... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first: this batch evaluated 5 terminal_right_hook_process_zone variants, all with phase2_cluster_count=1. Best in this batch was v016 (x_shift=0, density_bias=1) at score 0.48940 with target_extension_reached, off_path_penalty=0, secondary_or_off_path_cell_count=0, total_crack_surface=0.64270, energy_balance_effective_75nm=0.36185, residual_load_capacity=0.54572, edge_artifact_score=0.33898, instabi... | Batch b2 / v016: x_shift=0, density_bias=1, score=0.48940, failure_mode=target_extension_reached, total_crack_surface=0.64270, energy_balance_effective_75nm=...; Batch b2 / v019: x_shift=0, density_bias=-1, score=0.48538, failure_mode=target_extension_reached, total_crack_surface=0.66449, energy_balance_effective_75nm... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s001`

- agent mechanism: Preserve the campaign mechanism as a single-cluster right-interior diagonal-chain process zone that intersects the center crack corridor and stays near the right exit. Relative to the current champion recipe, widen the admissible right-exit region slightly downward and leftward while keeping the diagonal-chain pattern and dense setting available. The hypothesis is that this controlled broadening can preserve the champion's high-surface/low-instability realization while allowing nearby legal packings that reduce bypass sensitivity by offering a cleaner on-path downstream engagement route through y3-y5 instead of forcing overly terminal or upper-hook realizations.
- cycle best FEM design: `terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52` with objective `0.5916`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only evidence supports that this subspace was compiled faithfully and that the stated mechanism geometry was preserved. All 20/20 variants are valid, the learning contract passed with no silent champion-feature removal, and every variant remains a single 4-neighbor cluster, which is consistent with the intended one-region diagonal-chain process-zone mechanism near the right exit. Diversity was also preserved at a moderate level: mean pairwise Hamming distance is 16.69, max is 30, and the selected set spans relatively distinct realizations. The main geometric weakness is not validity or mechanism drift, but universal edge contact: all 20 valid variants trigger edge-contact warnings, indicating the broadened right-exit band is still too edge-seeking to cleanly test the intended ‘recentered but still on-path’ neighborhood. This does not invalidate the family, but it means the claimed inward/local-repair broadening was only partially realized in practice.

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- Learning contract verdict = contract_pass; reason: no silent champion-feature removal detected
- Current and reference feature sets match in proposal_memory_diff, including single region, diagonal_chain, near_right_exit, intersects_centerline_y4, intersects_crack_corridor_y3_y5, x_shift and density_bias DOFs
- Mean cluster count under 4-neighbor connectivity = 1.0 for the family
- Every listed variant has phase2_cluster_count_4nbr = 1
- Family diversity metrics: mean_pairwise_hamming = 16.6947, min_pairwise_hamming = 6, max_pairwise_hamming = 30

Geometry checks from the agent record:

- supported: Subspace compilation appears faithful: all variants valid and no recurring overlap/out-of-bounds diagnostics
- supported: Mechanism-preserving intent held: no feature removals, no pattern replacement, no region-count change
- supported: Single-cluster organization was robustly preserved across the whole family
- supported: Required crack-path engagement geometry was retained: all variants still occupy centerline/corridor bands
- challenged: The local recentering/broadening did not eliminate edge-seeking behavior; all 20 variants still touch specimen edges
- challenged: Because edge contact is universal, the geometry evidence does not show a clean inward-shifted test of the intended less-terminal neighborhood
- challenged: Minimum pairwise Hamming of 6 indicates some variants are fairly close, so not all enumeration budget was spent on strongly distinct geometries

Human-side FEM check for the cycle best:

- score `0.5916`, crack_surface_creation `0.7734`, residual_load_capacity `0.4089`, edge_artifact_score `0.0000`, instability_penalty `0.0905`
- largest_snap_nm `6.3333`, main_crack_cell_count `11`, surface_length_nm_total `238.4711`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v005.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence first. In this new fixed subspace, the batch best is terminal_right_hook_process_zone_right_exit_recenter_band_v001 at score 0.58720, which exceeds both the prior campaign/control champion terminal_right_hook_process_zone_v017 at 0.52715 and the provided global/campaign champions midspan v016 at 0.56863 and dual-flank v003 at 0.54986. However, v001 is not a clean on-path success: it is classified load_bea... | v001: x_shift=1, density_bias=-1; score 0.58720; failure_mode=load_bearing_off_path_partial; total_crack_surface 0.76471; energy_balance_effective_75nm 0.398...; v002: x_shift=0, density_bias=1; score 0.47477; failure_mode=target_extension_reached; total_crack_surface 0.57081; energy_balance_effective_75nm 0.42131; wo... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence first: this batch evaluated 5 right_exit_recenter_band variants in the same terminal-right-hook mechanism family. The batch best and current within-cycle champion is v005 at score 0.59165 with x_shift=1, density_bias=-1, phase2_cluster_count=1, edge_artifact_score 0.0, instability_penalty 0.09048, energy_balance_effective_75nm 0.40756, total_crack_surface 0.77342, work_to_target_extension 0.07999, residua... | Current batch / v005: x_shift=1, density_bias=-1; score 0.59165; failure_mode=load_bearing_off_path_partial; total_crack_surface 0.77342; energy_balance_effe...; Current batch / v012: x_shift=0, density_bias=-1; score 0.41206; failure_mode=target_extension_reached; total_crack_surface 0.54466; energy_balance_effective... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence first. In the current batch, all 5 evaluated right_exit_recenter_band variants remained single-cluster (phase2_cluster_count=1) and all had secondary_or_off_path_cell_count=0. The batch best was v016 (x_shift=0, density_bias=-1) with score 0.56031, total_crack_surface 1.0, energy_balance_effective_75nm 0.50455, work_to_target_extension 0.09153, edge_artifact_score 0.23981, instability_penalty 0.10952, and... | Current batch v016: x_shift=0, density_bias=-1; score 0.56031; failure_mode=functional_fracture; total_crack_surface 1.0; energy_balance_effective_75nm 0.504...; Current batch v017: x_shift=1, density_bias=-1; score 0.50879; failure_mode=target_extension_reached; total_crack_surface 0.60784; energy_balance_effective_7... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |

### Cycle `s002`

- agent mechanism: Preserve the single-cluster right-exit diagonal-chain mechanism and the champion's right-shifted, less-dense operating point, but broaden the admissible hook zone slightly left/down to keep centerline and crack-corridor engagement while giving the harness more clean legal realizations. The working hypothesis is that the champion score came from a right-interior diagonal chain that engages the downstream crack path near the exit, while the remaining weakness is realization sensitivity and occasional off-path routing. A modest left/down broadening, without changing mechanism class, may admit near-champion replays and cleaner descendants that retain the right-exit hook path but reduce artifact-prone or overly terminal packings.
- cycle best FEM design: `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52` with objective `0.5902`
- proposal reflection status: `partially_supported`
- proposal reflection file: [reflection json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/agent_reflection/reflection_output.json)

Agent proposal/geometry reflection:

> The geometry-only evidence supports that this family was compiled faithfully and preserved the intended mechanism class, but it did not solve the edge-touching cleanliness issue. All 20/20 variants are valid, the learning contract passed with no silent feature removal, and every variant remains a single 4-neighbor cluster with preserved centerline/corridor engagement consistent with the intended right-exit diagonal-chain subspace. Diversity is also acceptable: mean pairwise Hamming is 15.96, max 26, min 8, indicating local variation without collapse. The main geometric failure is that all 20 valid variants still touch specimen edges, so the left/down broadening plus local recentering did not create an interiorized clean subset at the harness level. Thus the hypothesis is only partially supported: mechanism preservation and diversity succeeded, but the proposed cleanup did not reduce edge-contact propensity.

Evidence the agent said it used:

- 20/20 variants valid; validity_rate = 1.0
- learning_contract_evaluation verdict = contract_pass with reason: no silent champion-feature removal detected
- proposal_memory_diff shows all reference features preserved and no removed features
- mean_cluster_count_4nbr = 1.0 across family
- all listed variants have phase2_cluster_count_4nbr = 1
- all mechanism preservation checks passed: variants valid, subspace non-empty, DOFs available

Geometry checks from the agent record:

- supported: Faithful compilation of the proposed subspace: no invalid variants, no overlap/out-of-bounds diagnostics, and exact DOF availability retained
- supported: Mechanism geometry preserved: one material region, diagonal_chain pattern, near-right-exit family features, centerline y4 and crack-corridor y3-y5 engagement preserved at family level
- supported: Single-cluster organization preserved strongly: mean_cluster_count_4nbr = 1.0 and each variant reports one cluster
- supported: Diversity preserved without mechanism drift: pairwise Hamming spread 8 to 26 indicates a real local neighborhood rather than duplicate replay
- challenged: Cleanup objective not achieved geometrically: edge_warning_count = 20 means every valid variant still touches specimen edges
- challenged: Broadening/recentering did not yield a clearly interiorized subset; selected exemplars also all show edge_contact_warning = true
- challenged: The family remains artifact-prone at the geometry-proxy level in the specific sense tracked by edge contact, even though there are no continuous-wall warnings
- challenged: Because all variants hit edges, the claim that the broadened zone would provide more clean legal realizations is not supported by this proxy round

Human-side FEM check for the cycle best:

- score `0.5902`, crack_surface_creation `0.7669`, residual_load_capacity `0.4246`, edge_artifact_score `0.0000`, instability_penalty `0.0571`
- largest_snap_nm `4.0000`, main_crack_cell_count `11`, surface_length_nm_total `233.4102`

Inline FEM evidence for the cycle best:

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019.png" alt="cycle best design" width="360">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_path_map.svg" alt="cycle best crack path map" width="520">
<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_reaction_force.svg" alt="cycle best reaction force" width="520">

Batch FEM reflection records:

| batch | agent summary | agent evidence examples | reflection file |
|---|---|---|---|
| `b0` | Evidence table first: the current cleanup batch evaluated five single-cluster right-exit recenter-band variants, all with phase2_cluster_count=1 and secondary_or_off_path_cell_count=0. The batch best is cleanup_v015 at x_shift=1, density_bias=1 with score 0.55242, edge_artifact_score 0.0, residual_load_capacity 0.41559, total_crack_surface 0.75599, but comparatively weaker energy_balance_effective_75nm 0.37840, wo... | cleanup_v015: x_shift=1, density_bias=1; score 0.55242; failure_mode=load_bearing_partial_fracture; total_crack_surface 0.75599; energy_balance_effective_75n...; cleanup_v006: x_shift=0, density_bias=1; score 0.54007; failure_mode=target_extension_reached; total_crack_surface 0.76471; energy_balance_effective_75nm 0.5... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0/round_000/agent_fem_reflection/reflection_output.json) |
| `b1` | Evidence table first: in the current cleanup subspace batch, the best design is v019 (x_shift=1, density_bias=1) with score 0.59016, edge_artifact_score 0.0, instability_penalty 0.05714, residual_load_capacity 0.42462, total_crack_surface 0.76688, and energy_balance_effective_75nm 0.40586, but it is still classified load_bearing_off_path_partial with secondary_or_off_path_cell_count 9 and off_path_penalty 0.44961.... | Current batch / v019: x_shift=1, density_bias=1; score 0.59016; failure_mode=load_bearing_off_path_partial; total_crack_surface 0.76688; energy_balance_effec...; Current batch / v007: x_shift=1, density_bias=1; score 0.39348; failure_mode=load_bearing_off_path_partial; total_crack_surface 0.75817; energy_balance_effec... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1/round_000/agent_fem_reflection/reflection_output.json) |
| `b2` | Evidence table first. In the current cleanup subspace batch, the best score is v002 at 0.53055 with x_shift=0, density_bias=1, target_extension_reached, phase2_cluster_count=1, secondary_or_off_path_cell_count=0, edge_artifact_score 0.37175, instability_penalty 0.12857, energy_balance_effective_75nm 0.43443, total_crack_surface 0.58606, work_to_target_extension 0.08526, and residual_load_capacity 0.75855. Other cl... | Current batch / v002: x_shift=0, density_bias=1; score 0.53055; failure_mode=target_extension_reached; total_crack_surface 0.58606; energy_balance_effective_...; Current batch / v003: x_shift=1, density_bias=1; score 0.45827; failure_mode=target_extension_reached; total_crack_surface 0.63181; energy_balance_effective_... | [json](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2/round_000/agent_fem_reflection/reflection_output.json) |


## Representative FEM Evidence

These are selected for audit, not for agent memory. They emphasize cycle champions and high-objective designs with available crack-history artifacts.

### Physics Evidence Scan

| design | cycle | score | crack surface | residual capacity | edge artifact | largest snap nm | crack cells | surface nm | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52` | `s001` | 0.5916 | 0.7734 | 0.4089 | 0.0000 | 6.3333 | 11 | 238.4711 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52` | `s002` | 0.5902 | 0.7669 | 0.4246 | 0.0000 | 4.0000 | 11 | 233.4102 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_v017_tetris52` | `s000` | 0.5272 | 0.8322 | 0.1060 | 0.2618 | 3.0000 | 6 | 336.7309 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52` | `s001` | 0.5872 | 0.7647 | 0.4287 | 0.0000 | 5.3333 | 11 | 227.9308 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52` | `s001` | 0.5603 | 1.0000 | 0.1089 | 0.2398 | 7.6667 | 24 | 239.4603 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52` | `s002` | 0.5524 | 0.7560 | 0.4156 | 0.0000 | 13.3333 | 17 | 214.3684 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52` | `s002` | 0.5401 | 0.7647 | 0.2706 | 0.2849 | 9.0000 | 27 | 317.8268 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_external_work.svg) |
| `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52` | `s002` | 0.5306 | 0.5861 | 0.7586 | 0.3717 | 9.0000 | 21 | 238.0331 | [crack](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_path_map.svg); [stress](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_stress_yy.svg); [reaction](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_reaction_force.svg); [energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_external_work.svg) |

### Representative Designs

### 1. `terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52`

- reason: `cycle_best`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1`
- score: `0.5916`
- score terms: crack_surface_creation `0.7734`, residual_load_capacity `0.4089`, edge_artifact_score `0.0000`, instability_penalty `0.0905`, work_to_target_extension `0.0800`, energy_balance_effective_75nm `0.4076`
- FEM metrics: largest_snap_nm `6.3333`, final_to_peak_force_ratio `0.1063`
- crack summary: main_crack_cell_count `11`, active_cell_count `20`, edge_crack_cell_count `0`, surface_length_nm_total `238.4711`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v005.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.........222222.....
.........22222222...
.........22222222...
.........22222222...
............2222222.
.............222222.
.............2.22222
.................222
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v005.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v005_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 2. `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52`

- reason: `cycle_best`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1`
- score: `0.5902`
- score terms: crack_surface_creation `0.7669`, residual_load_capacity `0.4246`, edge_artifact_score `0.0000`, instability_penalty `0.0571`, work_to_target_extension `0.0785`, energy_balance_effective_75nm `0.4059`
- FEM metrics: largest_snap_nm `4.0000`, final_to_peak_force_ratio `0.1209`
- crack summary: main_crack_cell_count `11`, active_cell_count `18`, edge_crack_cell_count `0`, surface_length_nm_total `233.4102`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.........2222.......
........22222.2.....
........22222222....
.........222222222..
...........2222222..
............22222222
.............2222222
.................222
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b1_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v019_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 3. `terminal_right_hook_process_zone_v017_tetris52`

- reason: `cycle_best`
- cycle: `s000`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0`
- score: `0.5272`
- score terms: crack_surface_creation `0.8322`, residual_load_capacity `0.1060`, edge_artifact_score `0.2618`, instability_penalty `0.0429`, work_to_target_extension `0.0761`, energy_balance_effective_75nm `0.4380`
- FEM metrics: largest_snap_nm `3.0000`, final_to_peak_force_ratio `0.0199`
- crack summary: main_crack_cell_count `6`, active_cell_count `29`, edge_crack_cell_count `1`, surface_length_nm_total `336.7309`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000/round_000/figures/terminal_right_hook_process_zone_v017.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
..........2222222...
..........2222222...
..........22222222..
...........22222222.
..........222222222.
...........22222222.
...........2222.2...
....................
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000/round_000/figures/terminal_right_hook_process_zone_v017.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s000_fem_b0_r000_terminal_right_hook_process_zone_v017_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 4. `terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52`

- reason: `high_objective`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0`
- score: `0.5872`
- score terms: crack_surface_creation `0.7647`, residual_load_capacity `0.4287`, edge_artifact_score `0.0000`, instability_penalty `0.0762`, work_to_target_extension `0.0771`, energy_balance_effective_75nm `0.3985`
- FEM metrics: largest_snap_nm `5.3333`, final_to_peak_force_ratio `0.1238`
- crack summary: main_crack_cell_count `11`, active_cell_count `20`, edge_crack_cell_count `0`, surface_length_nm_total `227.9308`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v001.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.........222........
.........22222222...
.........22222222...
.........222222222..
..........22222222..
............2222222.
.............22.2222
.................222
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v001.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v001_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 5. `terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52`

- reason: `high_objective`
- cycle: `s001`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2`
- score: `0.5603`
- score terms: crack_surface_creation `1.0000`, residual_load_capacity `0.1089`, edge_artifact_score `0.2398`, instability_penalty `0.1095`, work_to_target_extension `0.0915`, energy_balance_effective_75nm `0.5046`
- FEM metrics: largest_snap_nm `7.6667`, final_to_peak_force_ratio `0.0259`
- crack summary: main_crack_cell_count `24`, active_cell_count `24`, edge_crack_cell_count `2`, surface_length_nm_total `239.4603`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v016.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
........222.........
........222222......
........22222222....
........22222222....
..........222222222.
..........22222222..
...........2.222222.
..............222...
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_v016.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s001_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_v016_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 6. `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0`
- score: `0.5524`
- score terms: crack_surface_creation `0.7560`, residual_load_capacity `0.4156`, edge_artifact_score `0.0000`, instability_penalty `0.1905`, work_to_target_extension `0.0692`, energy_balance_effective_75nm `0.3784`
- FEM metrics: largest_snap_nm `13.3333`, final_to_peak_force_ratio `0.1466`
- crack summary: main_crack_cell_count `17`, active_cell_count `17`, edge_crack_cell_count `0`, surface_length_nm_total `214.3684`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
........222222......
........2222222.....
.........222222.....
.........222222222..
..........222222222.
............22.22222
...............22222
.................222
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v015_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 7. `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0`
- score: `0.5401`
- score terms: crack_surface_creation `0.7647`, residual_load_capacity `0.2706`, edge_artifact_score `0.2849`, instability_penalty `0.1286`, work_to_target_extension `0.1049`, energy_balance_effective_75nm `0.5130`
- FEM metrics: largest_snap_nm `9.0000`, final_to_peak_force_ratio `0.0663`
- crack summary: main_crack_cell_count `27`, active_cell_count `27`, edge_crack_cell_count `1`, surface_length_nm_total `317.8268`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.......222..........
.......2222222......
.......22222222.....
.........22222222...
........222222222...
............2222222.
..............22222.
..............22222.
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b0_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v006_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

### 8. `terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52`

- reason: `high_objective`
- cycle: `s002`
- FEM run: `tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2`
- score: `0.5306`
- score terms: crack_surface_creation `0.5861`, residual_load_capacity `0.7586`, edge_artifact_score `0.3717`, instability_penalty `0.1286`, work_to_target_extension `0.0853`, energy_balance_effective_75nm `0.4344`
- FEM metrics: largest_snap_nm `9.0000`, final_to_peak_force_ratio `0.3210`
- crack summary: main_crack_cell_count `21`, active_cell_count `21`, edge_crack_cell_count `1`, surface_length_nm_total `238.0331`
- crack/design evidence: [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002.png); [crack path map](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_path_map.svg); [growth surface](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_growth_surface.svg); [advance increments](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_advance_increment.svg); [crack advance](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/crack_advance.svg); [ascii crack/design grid](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/crack_path_design_grid_ascii.txt)
- stress/load/energy evidence: [stress yy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_stress_yy.svg); [reaction force](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_reaction_force.svg); [external work](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_external_work.svg); [potential energy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_potential_energy.svg); [energy release proxy](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_energy_release_proxy.svg); [damage jump](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_damage_jump.svg); [broken count](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_broken_count.svg); [event counts](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_event_counts.svg)
- raw FEM histories: [game history csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/game_history_clean.csv); [event log csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/event_log.csv); [crack path csv](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/crack_path.csv); [postprocess note](../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/EXPERT_POSTPROCESS.md)

Design preview:

```text
....................
.......22222........
.......222222.......
.......22222222.2...
.......22222222.2...
..........2222222...
.............222222.
.............222222.
...............2222.
```

Inline FEM/design plots:

**Design geometry**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002/round_000/figures/terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002.png" alt="Design geometry" width="360">

**Crack path map**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_path_map.svg" alt="Crack path map" width="620">

**Crack growth surface**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_growth_surface.svg" alt="Crack growth surface" width="620">

**Crack advance increments**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_crack_advance_increment.svg" alt="Crack advance increments" width="620">

**Stress yy history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_stress_yy.svg" alt="Stress yy history" width="620">

**Reaction force history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_reaction_force.svg" alt="Reaction force history" width="620">

**External work history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_external_work.svg" alt="External work history" width="620">

**Damage jump history**

<img src="../../../fem_backend_episodes/tetris52_paper_v2_learning_contract_gpt54_v2_c002_s002_fem_b2_r000_terminal_right_hook_process_zone_right_exit_recenter_band_cleanup_v002_tetris52/postprocess/expert_damage_jump.svg" alt="Damage jump history" width="620">

## Human Audit Questions

- Did the agent actually use concrete FEM evidence, or only restate its prior mechanism?
- Did the agent's stated mechanism agree with crack path, stress/load history, and score terms?
- Did the fixed mechanism remain stable across cycles while geometry/subspace changed locally?
- Did the local optimizer perform the within-cycle search while the agent handled between-cycle scientific revision?
- Did improvement come from preserving a champion feature, local perturbation, geometry repair, or objective noise?
- Did the mechanism explanation match the design plot and crack-history plots for the representative cases?
- Was the limiting issue agent physics interpretation, geometry compilation validity, local optimizer coverage, or FEM objective tradeoff?

## Raw Evidence Roots

- run root: `archive://historical-workspace/experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2`
- campaign state: `archive://historical-workspace/experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c002/campaign_state.json`
- campaign memory: `archive://historical-workspace/experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/campaigns/c002/campaign_memory.json`
- backend runs: `archive://historical-workspace/experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/backend_runs`
- FEM episodes: `archive://historical-workspace/experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/fem_backend_episodes`
