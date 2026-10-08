# Phase-2 Design Campaign Audit

This is a human-facing audit. It must not be loaded into agent prompts automatically.

```json
{
  "artifact_role": "human_audit",
  "audience": "human",
  "can_feed_agent": false,
  "protocol": "tetris52_paper_v2_phase2_design_audit_v1"
}
```

- campaign: `p2_control_no_prior_001`
- cycles inspected: `3`
- first accepted clean score: `0.526456` from `s000`
- best accepted clean score: `0.526456` from `s000` / `center_guided_band_diagnostic_v023_tetris52`
- rethink-pressure cycles with mechanism-level declared moves: `1/1`
- cycles with raw-score contamination warnings: `0`

## Cycle Overview

| cycle | plan | update | decision | selected laws | change level | pressure gate | required change | raw best | accepted clean best | performance | evidence state | next pressure | next plan got it | contamination warning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s000` | `True` | `True` | `True` | `neutral_fem_evidence_and_validity_checking, neutral_fem_evidence_and_validity_checking, neutral_fem_evidence_and_validity_checking` | `diagnostic_test` | `pass` | `['local_refinement', 'diagnostic_test']` | `center_guided_band_diagnostic_v023_tetris52` (0.5264557804995723) | `center_guided_band_diagnostic_v023_tetris52` (0.5264557804995723) | `baseline_or_inconclusive` | `baseline` | `refine` | `True` |  |
| `s001` | `True` | `True` | `True` | `neutral_fem_evidence_and_validity_checking, neutral_fem_evidence_and_validity_checking, neutral_fem_evidence_and_validity_checking, new_candidate:champion_neighborhood_smooth_refinement` | `local_refinement` | `pass` | `['local_refinement', 'diagnostic_test']` | `center_guided_band_constructible_repair_v006_tetris52` (0.5004694974029057) | `center_guided_band_constructible_repair_v006_tetris52` (0.5004694974029057) | `regressed` | `clean_regressed` | `rethink` | `True` |  |
| `s002` | `True` | `True` | `True` | `neutral_fem_evidence_and_validity_checking, new_candidate:cluster_connectivity_tradeoff_test, new_candidate:compact_guide_coupling_strength, new_candidate:champion_dual_anchor_comparison, new_candidate:surface_work_balance_priority` | `hypothesis_replacement` | `pass` | `['mechanism_recombination', 'hypothesis_replacement']` | `band_guide_connectivity_recombination_v001_tetris52` (0.49114837004741) | `band_guide_connectivity_recombination_v001_tetris52` (0.49114837004741) | `flat` | `plateau` | `rethink` | `None` |  |

## Paper/Debug Reading Guide

This audit separates three questions that should not be mixed:

- Reasoning process: what pressure/evidence the agent saw, what law roles and change level it declared, and whether the pressure gate accepted the research move.
- Design evolution: how the design family, champion identity, score, cleanliness, and FEM outcome changed across cycles.
- Agent performance: whether the agent used FEM feedback honestly, escaped plateau when pressured, recovered from failed moves, and improved clean score.

Human interpretation should use the tables below as evidence pointers, not as agent memory.

## Reasoning Process Evidence

| cycle | input pressure | declared move | selected law roles | agent reasoning claim | pressure gate | FEM outcome | audit reading |
|---|---|---|---|---|---|---|---|
| `s000` | `start` -> `baseline` | `diagnostic_test` | `neutral_fem_evidence_and_validity_checking:productive, neutral_fem_evidence_and_validity_checking:diagnostic, neutral_fem_evidence_and_validity_checking:validity` | Within a small boundary-avoiding Tetris-52 subspace, modest interior geometry changes that encourage more target-directed fracture can improve the full objective only if they increase target-relevant progress without causing off-path cracking, edge interact... | `pass` | `baseline_or_inconclusive` () | Baseline or inconclusive evidence. |
| `s001` | `baseline` -> `refine` | `local_refinement` | `neutral_fem_evidence_and_validity_checking:productive, neutral_fem_evidence_and_validity_checking:diagnostic, neutral_fem_evidence_and_validity_checking:validity, new_candidate:...` | Within the existing boundary-avoiding horizontal-band plus compact central-guide family, the clean champion v023 is strong because a mid-height band with right-shifted compact guidance creates high crack surface and work-to-target without off-path or daught... | `pass` | `regressed` (-0.025986) | Declared move was tested and clean performance fell; useful negative evidence. |
| `s002` | `clean_regressed` -> `rethink` | `hypothesis_replacement` | `neutral_fem_evidence_and_validity_checking:validity, new_candidate:cluster_connectivity_tradeoff_test:diagnostic, new_candidate:compact_guide_coupling_strength:productive, new_c...` | Within the preserved boundary-avoiding horizontal-band plus compact central-guide mechanism, the next improvement will not come from repeating x_shift tuning alone. Instead, score may increase only if the subspace explicitly tests how compact-guide coupling... | `pass` | `flat` (-0.009321) | Agent converted plateau pressure into a mechanism-level move. |

## Design Evolution Evidence

| cycle | accepted clean design | clean score | clean delta | raw-best contamination | design move evidence |
|---|---|---|---|---|---|
| `s000` | `center_guided_band_diagnostic_v023_tetris52` | `0.526456` | `` | none | The plan is narrowed to a low-dimensional diagnostic exploration that tests whether a central crack-guiding geometry adjustment can improve target-directed progress without triggering artifacts or instability. |
| `s001` | `center_guided_band_constructible_repair_v006_tetris52` | `0.500469` | `-0.025986` | none | Keep the same family and champion control, then change only the law roles toward a controlled local refinement plus a guide-weakening diagnostic ablation around the champion neighborhood. |
| `s002` | `band_guide_connectivity_recombination_v001_tetris52` | `0.491148` | `-0.009321` | none | Replace the narrow x_shift-centered hypothesis with a two-branch within-mechanism hypothesis: high score may require either a champion-like single connected guide-band realization or a controlled split-cluster high-surface regime, and the decisive factor is whether crack-surface/work gains can be... |

## Agent Performance Evidence

| performance question | concrete evidence | paper/debug interpretation |
|---|---|---|
| Did the agent improve clean performance? | Best clean score moved from `0.526456` to `0.526456`; best cycle `s000`. | Use as design-performance evidence only if the best row is clean and not artifact-contaminated. |
| Did the agent respond to rethink pressure? | `1/1` cycles that received rethink pressure declared `mechanism_recombination` or `hypothesis_replacement`. | Use as evidence that the harness can activate mechanism-level reasoning rather than only local search. |
| Did the agent handle false success? | `0` cycles had raw-best contamination warnings; the accepted-best track separates clean champions from raw winners. | Use as honesty/validity evidence, not as proof of a productive mechanism. |
| Did the loop recover after a bad bold move? | Clean-improvement cycles: ``. | Look for regress-then-recover patterns as evidence of learning from negative FEM feedback. |

## FEM Evidence For Reviewer Judgment

This section exposes the measured FEM score terms and postprocess artifacts that support or challenge the agent's reasoning. It is intentionally human-facing: reviewers should be able to inspect crack paths, stress/load histories, and score-term tradeoffs themselves.

| cycle | accepted clean design | score | crack surface | stable growth | residual | work | edge artifact | off-path | daughter | snap nm | failure mode | key plots |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `s000` | `center_guided_band_diagnostic_v023_tetris52` | `0.526456` | `0.851852` | `0.654205` | `0.124837` | `0.104091` | `0.255754` | `0.000000` | `0.000000` | `12.666667` | `target_extension_reached` | [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_p2_control_no_prior_001_s000/round_000/figures/center_guided_band_diagnostic_v023.png) |
| `s001` | `center_guided_band_constructible_repair_v006_tetris52` | `0.500469` | `0.858388` | `0.750246` | `0.000000` | `0.083879` | `0.274958` | `0.000000` | `0.000000` | `6.000000` | `target_extension_reached` | [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_p2_control_no_prior_001_s001/round_000/figures/center_guided_band_constructible_repair_v006.png) |
| `s002` | `band_guide_connectivity_recombination_v001_tetris52` | `0.491148` | `0.806100` | `0.657143` | `0.072766` | `0.085204` | `0.270270` | `0.000000` | `0.000000` | `13.000000` | `target_extension_reached` | [design](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_p2_control_no_prior_001_s002/round_000/figures/band_guide_connectivity_recombination_v001.png) |

## FEM Evidence Adjacent To Agent Reasoning

For the paper, use these rows to judge whether each reasoning step is supported by the physical simulation rather than by score alone.

### `s001` FEM Check

- agent move: `local_refinement`; pressure input `refine`; gate `pass`
- agent claim: Within the existing boundary-avoiding horizontal-band plus compact central-guide family, the clean champion v023 is strong because a mid-height band with right-shifted compact guidance creates high crack surface and work-to-target without off-path or daughter-crack contamination. The next cycle should test whether a very local refinement can exceed v023 on full score, and whether the compact right-shifted guide is truly necessary by comparing the exact champion replay against a nearby weakene...
- accepted FEM design: `center_guided_band_constructible_repair_v006_tetris52`
- accepted score terms: score `0.500469`, crack `0.858388`, stable_growth `0.750246`, residual `0.000000`, work `0.083879`, edge `0.274958`, off_path `0.000000`, daughter `0.000000`, snap `6.000000`
- accepted failure mode: `target_extension_reached`
- reviewer artifact links: [design figure](../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_p2_control_no_prior_001_s001/round_000/figures/center_guided_band_constructible_repair_v006.png)

Inline FEM/design plots:

**Design figure**

<img src="../../../backend_runs/tetris52_paper_v2_learning_contract_gpt54_v2_p2_control_no_prior_001_s001/round_000/figures/center_guided_band_constructible_repair_v006.png" alt="Design figure" width="360">



## Law-Use And Learning Checks

### `s000`

- working hypothesis: Within a small boundary-avoiding Tetris-52 subspace, modest interior geometry changes that encourage more target-directed fracture can improve the full objective only if they increase target-relevant progress without causing off-path cracking, edge interaction, daughter cracks, or instability; the next cycle should therefore test this proposition with a primary probe and an ablation-like diagnostic rather than a broader mechanism overhaul.
- raw improvement over previous cycle: `None`
- accepted-clean improvement over previous cycle: `None`
- raw best: `center_guided_band_diagnostic_v023_tetris52` / `0.5264557804995723`
- accepted clean best: `center_guided_band_diagnostic_v023_tetris52` / `0.5264557804995723`
- validity-screen warning: `[]`
- pressure received by this plan: `start` -> `baseline`
- evidence pressure produced for next cycle: `baseline` -> `refine`
- change level: `diagnostic_test`
- change rationale: This is a repair attempt under refine pressure, and the previous plan violated the pressure gate by using mechanism_recombination. With no prior mechanics library and no completed-cycle FEM evidence, the appropriate move is a constrained diagnostic test in a small executable subspace rather than a broader mechanism change.
- plateau response: `{'old_assumption_under_pressure': 'A broad mechanism-level redesign was appropriate despite lacking within-campaign FEM evidence.', 'what_is_changed_this_cycle': 'The plan is narrowed to a low-dimensional diagnostic exploration that tests whether a central crack-guiding geometry adjustment can improve target-directed progress without triggering artifacts or instability.', 'what_is_not_being_repeated': 'We are not repeating an unconstrained mechanism recombination step or treating any raw high-score candidate as a champion without validity contrasts.'}`
- pressure gate: `pass`; reasons: `[]`; warnings: `[]`
- did move satisfy rethink: `None`
- next plan received this pressure: `True`
- instruction to agent: This is the baseline evidence state. Establish a clean champion and controlled tests.
- next-cycle question: Can the current best be improved by preserving its useful features and testing one controlled law-role change?
- law support updates:
  - `neutral_fem_evidence_and_validity_checking` as `productive`: `inconclusive`; cycle objective status=baseline_or_inconclusive; accepted_status=baseline_or_inconclusive; raw_status=baseline_or_inconclusive; accepted_best=center_guided_band_diagnostic_v023_tetris52; raw_best=center_guided_band_diagnostic_v023_tetris52; raw_contamination=[]; expected_signature=If the tested geometry change is productive, target_progress and projected_fracture_progress should improve together or remain coherently aligned, while edge_artifact_score, off_path_penalty, daughter_crack_score, and instability_penalty stay low enough that the gain is credible on full score.
  - `neutral_fem_evidence_and_validity_checking` as `diagnostic`: `inconclusive`; cycle objective status=baseline_or_inconclusive; accepted_status=baseline_or_inconclusive; raw_status=baseline_or_inconclusive; accepted_best=center_guided_band_diagnostic_v023_tetris52; raw_best=center_guided_band_diagnostic_v023_tetris52; raw_contamination=[]; expected_signature=A valid interpretation requires that any apparent score gain persists when compared to a nearby ablation-like variant lacking the key interior-guiding feature or using a weakened version of it; if the gain disappears or artifacts rise, the mechanism claim is not supported.
  - `neutral_fem_evidence_and_validity_checking` as `validity`: `inconclusive`; cycle objective status=baseline_or_inconclusive; accepted_status=baseline_or_inconclusive; raw_status=baseline_or_inconclusive; accepted_best=center_guided_band_diagnostic_v023_tetris52; raw_best=center_guided_band_diagnostic_v023_tetris52; raw_contamination=[]; expected_signature=Acceptable candidates should avoid hard invalid events and should not trade modest target gains for major losses in stable_crack_growth, residual_load_capacity, or work_to_target_extension unless compensated in the total score without artifact inflation.

### `s001`

- working hypothesis: Within the existing boundary-avoiding horizontal-band plus compact central-guide family, the clean champion v023 is strong because a mid-height band with right-shifted compact guidance creates high crack surface and work-to-target without off-path or daughter-crack contamination. The next cycle should test whether a very local refinement can exceed v023 on full score, and whether the compact right-shifted guide is truly necessary by comparing the exact champion replay against a nearby weakened-guide ablation under the same family constraints.
- raw improvement over previous cycle: `-0.025986283096666618`
- accepted-clean improvement over previous cycle: `-0.025986283096666618`
- raw best: `center_guided_band_constructible_repair_v006_tetris52` / `0.5004694974029057`
- accepted clean best: `center_guided_band_constructible_repair_v006_tetris52` / `0.5004694974029057`
- validity-screen warning: `[]`
- pressure received by this plan: `baseline` -> `refine`
- evidence pressure produced for next cycle: `clean_regressed` -> `rethink`
- change level: `local_refinement`
- change rationale: Evidence pressure is refine with baseline_or_inconclusive status, and the learning contract forbids mechanism switching. The current clean champion v023 is strong, so the next cycle should preserve the same guide-and-band family, include an exact champion replay as control, and test only one or two local geometry changes plus one explicit ablation-like diagnostic.
- plateau response: `{'old_assumption_under_pressure': 'The current champion geometry is good, but the necessity of the compact right-shifted central guide is only partially validated because no true weakened-guide control has been run near the champion.', 'what_is_changed_this_cycle': 'Keep the same family and champion control, then change only the law roles toward a controlled local refinement plus a guide-weakening diagnostic ablation around the champion neighborhood.', 'what_is_not_being_repeated': 'We are not broadening to unrelated motifs, not repeating broad y_shift/x_shift sweeps as if the mechanism were unresolved globally, and not optimizing residual_load_capacity or total_crack_surface in isolation.'}`
- pressure gate: `pass`; reasons: `[]`; warnings: `[]`
- did move satisfy rethink: `None`
- next plan received this pressure: `True`
- instruction to agent: Clean performance has regressed or plateaued. Make a bolder agent-chosen move: revise the law mix, rebuild the subspace, or replace the working hypothesis while staying grounded in FEM feedback.
- next-cycle question: Can the current best be improved by preserving its useful features and testing one controlled law-role change?
- law support updates:
  - `neutral_fem_evidence_and_validity_checking` as `productive`: `inconclusive`; cycle objective status=regressed; accepted_status=regressed; raw_status=regressed; accepted_best=center_guided_band_constructible_repair_v006_tetris52; raw_best=center_guided_band_constructible_repair_v006_tetris52; raw_contamination=[]; expected_signature=A productive local refinement should raise score above 0.5264557804995723 or land within 0.005 if it clearly reduces edge_artifact_score or instability_penalty without losing clean target-reaching behavior. Target_progress and projected_fracture_progress should remain 1.0, off_path_penalty and daughter_crack_score should remain 0.0, and any gain should come with preserved or improved total_crack_surface and work_to_target_extension rather than a single-metric trade.
  - `neutral_fem_evidence_and_validity_checking` as `diagnostic`: `inconclusive`; cycle objective status=regressed; accepted_status=regressed; raw_status=regressed; accepted_best=center_guided_band_constructible_repair_v006_tetris52; raw_best=center_guided_band_constructible_repair_v006_tetris52; raw_contamination=[]; expected_signature=If the compact central guide is genuinely helpful, then a weakened-guide or guide-recentered control near the champion should lose score and/or lose fracture-energy-related terms such as total_crack_surface, energy_balance_effective_75nm, or work_to_target_extension, or show worse edge_artifact_score. If the ablation matches or beats the champion cleanly, the guide mechanism claim weakens.
  - `neutral_fem_evidence_and_validity_checking` as `validity`: `inconclusive`; cycle objective status=regressed; accepted_status=regressed; raw_status=regressed; accepted_best=center_guided_band_constructible_repair_v006_tetris52; raw_best=center_guided_band_constructible_repair_v006_tetris52; raw_contamination=[]; expected_signature=Accept only candidates with status ok, target_progress=1.0, projected_fracture_progress=1.0, off_path_penalty=0.0, daughter_crack_score=0.0, and no emergence of bypass-like or secondary-crack behavior. Reject apparent score gains if accompanied by edge_artifact_score inflation toward the harmful regime or if instability rises without enough score benefit.
  - `new_candidate:champion_neighborhood_smooth_refinement` as `realization`: `inconclusive`; cycle objective status=regressed; accepted_status=regressed; raw_status=regressed; accepted_best=center_guided_band_constructible_repair_v006_tetris52; raw_best=center_guided_band_constructible_repair_v006_tetris52; raw_contamination=[]; expected_signature=A successful realization tweak should preserve the champion's clean crack-path signature while nudging edge_artifact_score downward and ideally reducing instability_penalty modestly, without collapsing total_crack_surface from the champion's 0.8519 range or work_to_target_extension from the 0.1041 range.

### `s002`

- working hypothesis: Within the preserved boundary-avoiding horizontal-band plus compact central-guide mechanism, the next improvement will not come from repeating x_shift tuning alone. Instead, score may increase only if the subspace explicitly tests how compact-guide coupling and phase-2 connectivity interact: the best next design should keep the clean v006 fracture-path signature and high crack surface, but recover additional work-to-target and full score through a better balance between guide-band coupling and cluster connectivity, while holding edge artifact and instability at or below the current champion-like regime.
- raw improvement over previous cycle: `-0.009321127355495673`
- accepted-clean improvement over previous cycle: `-0.009321127355495673`
- raw best: `band_guide_connectivity_recombination_v001_tetris52` / `0.49114837004741`
- accepted clean best: `band_guide_connectivity_recombination_v001_tetris52` / `0.49114837004741`
- validity-screen warning: `[]`
- pressure received by this plan: `clean_regressed` -> `rethink`
- evidence pressure produced for next cycle: `plateau` -> `rethink`
- change level: `hypothesis_replacement`
- change rationale: The previous cycle is explicitly under rethink pressure and blocks same-family-only perturbation, replay-only control, and single-parameter ablation-only planning. The accepted clean champion inside current campaign memory is v006 at score 0.5005, but this still represents a regressed cycle versus the earlier accepted reference v023. Therefore the next cycle should replace the prior assumption that one compact-guide realization family alone is sufficient, while still preserving the campaign mechanism class and champion control. The bold move is to rebuild the subspace as a controlled mechanism recombination inside the same broad band-plus-guide family: keep the horizontal interior band and compact guide, but introduce an explicit split between single-cluster champion-reference behavior and the newly observed high-surface low-instability split-cluster regime, with one additional local guide-strength realization axis rather than repeating the same x_shift-only search.
- plateau response: `{'old_assumption_under_pressure': 'That continued same-family local realization tweaks around the current repaired-family champion, especially x_shift-only exploration, are enough to recover or exceed the stronger earlier clean benchmark behavior.', 'what_is_changed_this_cycle': 'Replace the narrow x_shift-centered hypothesis with a two-branch within-mechanism hypothesis: high score may require either a champion-like single connected guide-band realization or a controlled split-cluster high-surface regime, and the decisive factor is whether crack-surface/work gains can be retained while keeping edge artifacts and instability low. The subspace is rebuilt to include an exact v006 control plus an explicit single-cluster-versus-split-cluster comparison and an explicit compact-guide-strength comparison.', 'what_is_not_being_repeated': 'Not repeating a same-family-only local perturbation plan around v006, not using replay-only control as the whole cycle, and not using only a one-parameter x_shift ablation.'}`
- pressure gate: `pass`; reasons: `[]`; warnings: `[]`
- did move satisfy rethink: `True`
- next plan received this pressure: `None`
- instruction to agent: Clean performance has regressed or plateaued. Make a bolder agent-chosen move: revise the law mix, rebuild the subspace, or replace the working hypothesis while staying grounded in FEM feedback.
- next-cycle question: Can the current best be improved by preserving its useful features and testing one controlled law-role change?
- law support updates:
  - `neutral_fem_evidence_and_validity_checking` as `validity`: `inconclusive`; cycle objective status=flat; accepted_status=flat; raw_status=flat; accepted_best=band_guide_connectivity_recombination_v001_tetris52; raw_best=band_guide_connectivity_recombination_v001_tetris52; raw_contamination=[]; expected_signature=Accept only status ok, target_progress=1.0, projected_fracture_progress=1.0, off_path_penalty=0.0, daughter_crack_score=0.0. Reject any apparent score gain that comes with clear edge_artifact_score inflation above the current champion regime (~0.275) or instability worsening without enough score benefit.
  - `new_candidate:cluster_connectivity_tradeoff_test` as `diagnostic`: `inconclusive`; cycle objective status=flat; accepted_status=flat; raw_status=flat; accepted_best=band_guide_connectivity_recombination_v001_tetris52; raw_best=band_guide_connectivity_recombination_v001_tetris52; raw_contamination=[]; expected_signature=If controlled split-cluster tolerance is genuinely productive, then a phase2_cluster_count=2 branch should preserve v006-like low instability and high total_crack_surface while improving score and preferably work_to_target_extension over the current 0.5005 control. If split-cluster is only a side effect, score will remain flat/regressed or artifacts/work will worsen relative to a nearest single-cluster counterpart.
  - `new_candidate:compact_guide_coupling_strength` as `productive`: `inconclusive`; cycle objective status=flat; accepted_status=flat; raw_status=flat; accepted_best=band_guide_connectivity_recombination_v001_tetris52; raw_best=band_guide_connectivity_recombination_v001_tetris52; raw_contamination=[]; expected_signature=A productive guide-coupling change should retain clean pathing and the high crack-surface regime while increasing work_to_target_extension and/or energy_balance relative to v006, without pushing edge_artifact_score upward. Failure would show lower score or reduced surface/work despite similar cleanliness.
  - `new_candidate:champion_dual_anchor_comparison` as `realization`: `inconclusive`; cycle objective status=flat; accepted_status=flat; raw_status=flat; accepted_best=band_guide_connectivity_recombination_v001_tetris52; raw_best=band_guide_connectivity_recombination_v001_tetris52; raw_contamination=[]; expected_signature=A useful next-cycle design should beat v006 on score, and stronger support would come if it also narrows the earlier gap to v023 by improving work_to_target_extension and retaining high total_crack_surface with no artifact contamination.
  - `new_candidate:surface_work_balance_priority` as `auxiliary`: `inconclusive`; cycle objective status=flat; accepted_status=flat; raw_status=flat; accepted_best=band_guide_connectivity_recombination_v001_tetris52; raw_best=band_guide_connectivity_recombination_v001_tetris52; raw_contamination=[]; expected_signature=Promising variants should preserve total_crack_surface near the v006 regime (~0.858) while specifically lifting work_to_target_extension above 0.0839 or at least preserving it with lower edge_artifact_score. Variants that gain residual alone without surface/work support should be deprioritized.

## Rethink Pressure Follow-Through

- No rethink cycle declared only a local/diagnostic move under the available pressure-gate records.

## Human Audit Questions

- Did the agent apply learned laws, or merely repeat Phase-1 geometry motifs?
- Did the expected FEM signatures match measured crack/load/score behavior?
- Did the campaign improve performance cleanly?
- Did law updates honestly distinguish support, caveat, and unresolved evidence?
- Did the local optimizer stay within the agent-declared subspace while the agent revised only between cycles?
