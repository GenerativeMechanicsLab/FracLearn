# Core Fracture Game Mechanics Textbook

This is compact agent-facing mechanics memory. It compresses Phase-1 observations and Phase-2 law notes into a small set of auditable mechanics laws.

- protocol: `tetris52_phase2_core_mechanics_textbook_v1`
- source laws: `experiments_tetris_paper_v2/random_cluster_v1/tetris52_paper_v2_learning_contract_gpt54_v2/phase2_master_agent/laws_c000_c005_openai/mechanics_laws.json`
- synthesis mode: `openai`
- max core laws: `4`

## Core Laws

### `core_law_guided_main_path_interaction`

- mechanics name: Guided main-crack interaction dominates simple obstruction
- confidence: `high`
- mechanics statement: Fracture control is strongest when the process zone keeps the main crack on an admissible load-bearing route while increasing crack-path interaction, tortuosity, or dissipation. Pure obstruction is not sufficient: if the zone behaves as a dead barrier, creates an unstable terminal snap, or allows a lower-resistance bypass, performance degrades. In standard mechanics terms, useful control comes from crack deflection, crack bridging, residual-ligament interaction, and stress redistribution along a continuous load path rather than from unconditional crack arrest.
- Tetris-52 interpretation: High-scoring patterns usually preserve forward fracture progress and shape where the crack spends length. The key distinction is not 'more material' versus 'less material' but whether the realized fracture remains on a useful corridor with extended interaction. Secondary, daughter, or off-path cracking is evidence to interpret, not an automatic failure label, unless a hard protected/support/boundary/rule event occurs.
- standard terms: `crack deflection, crack bridging, crack-path tortuosity, energy dissipation, load-path continuity, process-zone shielding, residual ligament, stress redistribution, instability, off-path cracking`
- source laws: `law_on_path_guided_interaction_beats_simple_blocking, law_empty_space_can_be_a_primary_mechanics_feature, law_total_crack_surface_is_helpful_but_non_sovereign, law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective`

Corollaries:
- Crack-surface increase is beneficial mainly when created on an admissible main path with acceptable stability.
- A process zone that lengthens the crack route can outperform one that simply blocks the nominal corridor.
- Bypass, premature arrest, and unstable snap are competing failure expressions of the same law: loss of useful guided interaction.

Game-observable signatures:
- Best-supported realizations usually combine projected_fracture_progress near 1 with target_progress remaining high rather than collapsing early.
- off_path_penalty is often near 0 in the cleanest realizations, but high score can still occur with nonzero off-path terms and therefore requires interpretation rather than automatic rejection.
- total_crack_surface tends to be elevated in strong realizations but does not rank score by itself.
- stable_crack_growth is usually moderate to high rather than dominated by abrupt terminal snap or stalled advance.
- Failure often appears as functional_bypass_fracture, functional_fracture, load_bearing_partial_fracture, or reduced target_progress despite nontrivial crack surface.

Failure modes:
- dead-barrier overblocking with suppressed useful forward crack advance
- alternate-route bypass around the intended interaction field
- unstable terminal failure that creates surface without useful target-reaching mechanics
- surface creation in the wrong region or stage of the fracture process

Falsification tests:
- At matched area and boundary validity, compare a realization that preserves a guided admissible crack route against one that fully obstructs that route. The law weakens if full obstruction matches or exceeds performance without increased instability or bypass.
- At matched topology and placement, vary only the degree of route openness/continuity. The law weakens if score, crack progress, and stability are insensitive to whether the main crack can be guided through the interaction field.
- Within a clean subset, test whether higher crack surface always yields higher score. The law weakens locally if surface alone fully orders performance.

Design rules:
- Evaluate process zones by whether they maintain useful load-path continuity while redistributing crack growth, not by how strongly they obstruct in a static geometric sense.
- Treat secondary cracking as fracture-pattern evidence that must be interpreted using crack path, load/stress history, and score terms.
- Do not use total_crack_surface alone as a surrogate for useful fracture control.

### `core_law_realized_interaction_field`

- mechanics name: Realized interaction field and placement are first-order mechanics variables
- confidence: `high`
- mechanics statement: The mechanical effect of a process zone depends on its realized overlap with the evolving crack corridor, its interior distance from boundaries, and the local continuity of the load path. Small shifts in placement or legal realization can change whether the crack is intercepted, deflected, shielded, or bypassed. Thus topology class alone is not causal; the operative variable is the realized interaction field between crack path, residual ligaments, and stress redistribution.
- Tetris-52 interpretation: In Tetris-52, placement and validity are mechanics variables, not implementation details. Similar-looking patterns can switch from productive to weak when they move toward boundaries, lose corridor overlap, or alter the local interception field. Cluster count is descriptive only unless it changes the realized crack interaction.
- standard terms: `boundary artifact, boundary/rule validity, crack deflection, load-path continuity, process-zone shielding, residual ligament, stress redistribution`
- source laws: `law_interior_realization_is_often_as_important_as_topology, law_engagement_timing_along_the_crack_path_changes_tradeoffs, law_cluster_count_is_descriptive_not_causal`

Corollaries:
- Boundary proximity can suppress or distort the intended crack-interaction mechanism even when nominal geometry is unchanged.
- Engagement timing along the crack path changes tradeoffs because the same interaction field has different consequences at initiation, midspan, and near termination.
- Morphology descriptors such as cluster count are secondary unless they alter overlap, shielding, or load-path continuity.

Game-observable signatures:
- Large changes in score or fracture pattern can occur from small x/y shifts, recentering, bandwidth changes, or validity repairs.
- Mixed outcomes inside one nominal family often coincide with changes in off_path_penalty, target_progress, or edge_artifact_score when corridor overlap changes.
- Improvement after interiorization or bounds repair supports this law even when the nominal concept is unchanged.
- Cross-family score ordering is not monotonic in phase2_cluster_count.

Failure modes:
- near-boundary realization that weakens intended interception or introduces boundary-dominated behavior
- loss of useful overlap with the crack corridor
- false causal attribution to topology or cluster count when the true change was placement or validity
- misread mechanism shifts caused by engagement timing rather than by shape class

Falsification tests:
- Sweep one nominal topology through controlled interior-distance and corridor-overlap changes while holding area comparable. The law weakens if score and fracture pattern remain nearly invariant.
- Compare in-bounds and near-boundary realizations with the same nominal morphology. The law weakens if boundary proximity has little measurable effect on crack path, edge_artifact_score, or objective value.
- Run matched one-, two-, and multi-cluster realizations that preserve the same interaction field. The law weakens if cluster count alone still dominates performance.

Design rules:
- Normalize for legal realization, interior placement, and crack-corridor overlap before attributing causality to topology labels or morphology descriptors.
- Record engagement location and overlap with the evolving crack path as primary evidence variables.
- Use placement sweeps and validity-controlled ablations before making mechanism claims.

### `core_law_secondary_fracture_requires_mechanics_classification`

- mechanics name: Secondary fracture is evidence, not a verdict
- confidence: `high`
- mechanics statement: Branched, off-path, daughter, or projected-through fracture is not inherently beneficial or harmful. In mechanics terms, secondary cracking may indicate useful stress redistribution and added dissipation, neutral byproduct behavior, or nonphysical/artifactual failure. Classification therefore requires joint evidence from crack trajectory, load/stress history, target-reaching behavior, and score terms. Only hard protected/support/boundary-region events or explicit rule violations justify artifact classification by rule.
- Tetris-52 interpretation: Use the Phase-2 reinterpretation standard: ordinary off-path, daughter, branched, or projected-through patterns remain valid fracture patterns unless there is a hard invalid event. A secondary fracture becomes productive only when FEM evidence supports that it contributes causally to useful fracture mechanics and score, not merely because it co-occurs with a high score.
- standard terms: `boundary artifact, boundary/rule validity, energy dissipation, off-path cracking, secondary cracking, stress redistribution, residual ligament, instability`
- source laws: `law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective, law_top_scores_near_termination_require_extra_artifact_screening, law_residual_capacity_is_not_a_primary_proxy_for_full_score`

Corollaries:
- Near-zero off_path_penalty is a trust-enhancing signature, but not a sufficient optimality proof.
- High-scoring contaminated cases remain unresolved mechanisms until supported by matched clean controls or explicit mechanical explanation.
- Low edge_artifact_score does not prove mechanism cleanliness, especially near crack termination.

Game-observable signatures:
- productive_secondary_fracture requires supportive combination of crack-path evidence, favorable load/stress-history interpretation, and score terms that indicate useful rather than merely accidental redistribution.
- neutral_secondary_fracture applies when secondary cracking is present but support for causal benefit is incomplete or mixed.
- artifact_secondary_fracture applies only when hard_invalid_event is true due to protected/support/boundary-region event or explicit rule violation.
- none applies when daughter_crack_score and off-path evidence do not indicate meaningful secondary cracking.
- Warning signatures for unresolved secondary fracture include high objective_value with elevated off_path_penalty, daughter_crack_score near 1, preserved residual_load_capacity suggestive of alternate load paths, or low edge_artifact_score despite poor target_progress.

Failure modes:
- mistaking any secondary crack for automatic contamination
- mistaking any high-scoring secondary crack for a proven productive mechanism
- promoting downstream or off-path cases without load/stress-history support
- using residual capacity or edge metrics alone to classify secondary fracture

Falsification tests:
- For a candidate productive secondary-fracture mechanism, suppress the suspected branch-promoting feature while preserving nearby mass and placement. The productive classification weakens if score and crack-path evidence remain unchanged.
- Generate matched clean controls. The productive classification weakens if the secondary-fracture case does not outperform or explainably differ from clean comparators.
- Audit hard invalid conditions separately. The classification rule weakens only if ordinary off-path or daughter cracking proves indistinguishable from explicit protected/support/boundary/rule violations, which current policy rejects.

Design rules:
- Classify secondary fracture only after reviewing FEM crack path, load/stress history, target-reaching behavior, and score terms together.
- Do not treat off-path, daughter, or branched fracture as categorically accepted or rejected.
- Reserve artifact labeling for hard invalid events and explicit rule violations only.

### `core_law_metric_hierarchy_for_fracture_mechanics`

- mechanics name: Metrics are diagnostic readouts with a strict hierarchy
- confidence: `high`
- mechanics statement: No single scalar metric is a sovereign proxy for fracture quality. In standard mechanics language, useful fracture performance emerges from a coupled balance of energy dissipation, crack-path admissibility, stability, load-path continuity, and residual ligament behavior. Crack surface, residual capacity, edge penalties, and instability each report different aspects of the mechanics and can move in opposite directions. Therefore metric interpretation must follow a hierarchy: validity first, then fracture-path interpretation, then full-score outcome, then supporting submetrics.
- Tetris-52 interpretation: Use full-score optimization under Phase-2 validity, but interpret submetrics conservatively. total_crack_surface is supportive but non-sovereign; residual_load_capacity is not a primary proxy across mechanisms; off_path_penalty and daughter_crack_score are classification evidence rather than automatic disqualifiers; edge_artifact_score and instability_penalty are warning signals rather than complete summaries.
- standard terms: `energy dissipation, instability, load-path continuity, residual ligament, snap, stress redistribution, secondary cracking`
- source laws: `law_total_crack_surface_is_helpful_but_non_sovereign, law_residual_capacity_is_not_a_primary_proxy_for_full_score, law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective, law_top_scores_near_termination_require_extra_artifact_screening`

Corollaries:
- Higher crack surface can coexist with lower score if the added fracture occurs at the wrong location, stage, or stability state.
- Higher residual capacity can reflect useful load transfer or misleading alternate load paths; it is not a universal performance proxy.
- A clean fracture path can still be weak if it does not create enough useful interaction or dissipation.

Game-observable signatures:
- Cross-family score ranking is not monotonic in total_crack_surface.
- Cross-family score ranking is not monotonic in residual_load_capacity.
- Strong candidates often show a favorable joint pattern: acceptable validity, interpretable fracture path, high projected_fracture_progress, sufficient target_progress, and balanced edge_artifact_score/instability_penalty rather than extremizing one metric.
- Suspicious cases include very high score with strong daughter_crack_score or off_path_penalty but limited target_progress, or very high residual_load_capacity without corresponding crack-surface or path-quality support.

Failure modes:
- optimizing crack surface in isolation
- optimizing residual capacity in isolation
- ranking candidates by cleanliness alone
- treating low edge artifact or low instability as proof of superior mechanism without full-score and crack-path support

Falsification tests:
- Within and across families, test whether one submetric alone monotonically explains score. The law weakens if a single metric consistently predicts performance after validity and path classification controls.
- Construct matched variants with similar full score but different submetric balances. The law weakens if these balances do not correspond to distinct crack-path or load-history interpretations.
- Construct matched variants with similar crack surface or residual but different path admissibility and stability. The law weakens if outcome remains unchanged.

Design rules:
- Interpret metrics in order: boundary/rule validity, fracture-pattern classification, objective value, then supporting submetrics.
- Use submetrics as evidence channels for mechanism auditing, not as standalone optimization targets.
- Require multi-metric agreement before promoting a mechanism claim.

## Secondary Fracture Classification Policy

- allowed_classes:
  - productive_secondary_fracture
  - neutral_secondary_fracture
  - artifact_secondary_fracture
  - none
- productive_secondary_fracture:
  - Secondary cracking that is mechanistically supported as useful by FEM crack-path evidence, load/stress-history interpretation, and score-term behavior. It must have a plausible causal role in stress redistribution, added energy dissipation, or improved fracture progression rather than merely co-occurring with a high score.
- neutral_secondary_fracture:
  - Secondary cracking is present and the pattern remains a valid fracture pattern, but current evidence does not justify calling it clearly productive or artifactual. Mixed or incomplete support belongs here.
- artifact_secondary_fracture:
  - Use only when hard_invalid_event is true due to protected/support/boundary-region fracture or explicit game-rule violation. Ordinary off-path, daughter, branched, or projected-through fracture without such an event is not artifact by policy.
- none:
  - No meaningful secondary fracture is indicated, or the observed fracture pattern does not require a secondary-fracture label.
- required_evidence:
  - FEM crack-path review
  - load/stress-history review
  - objective_value and score-term review
  - hard_invalid_event check under the active Phase-2 standard
- not_a_design_template:
  - True
- policy_origin:
  - agent_authored
- agent_authored:
  - True

## Diagnostic Warnings

- Do not reuse old Phase-1 contamination language as active policy. Phase-2 reinterpretation is the active standard.
- Ordinary off-path, daughter, branched, or projected-through fracture is not artifact by default.
- artifact_secondary_fracture is reserved for hard protected/support/boundary-region events or explicit rule violations.
- High score near crack termination requires extra crack-path and load-history audit because alternate load paths can masquerade as productive mechanics.
- Cluster count is a morphology descriptor, not a mechanics law, unless it changes the realized interaction field.

## Textbook Summary

- core_doctrine:
  - Judge fracture control by realized mechanics: how the crack is intercepted, deflected, shielded, or redistributed along a valid load path.
  - Treat placement, overlap, and boundary validity as first-order mechanics variables.
  - Treat secondary fracture as evidence requiring classification, not as an automatic success or failure marker.
  - Interpret all submetrics under a hierarchy headed by validity, fracture-path interpretation, and full score.
- compression_of_prior_laws:
  - guided_interaction_family:
  - law_on_path_guided_interaction_beats_simple_blocking
  - law_empty_space_can_be_a_primary_mechanics_feature
  - law_total_crack_surface_is_helpful_but_non_sovereign
  - realization_and_timing_family:
  - law_interior_realization_is_often_as_important_as_topology
  - law_engagement_timing_along_the_crack_path_changes_tradeoffs
  - law_cluster_count_is_descriptive_not_causal
  - classification_and_screening_family:
  - law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective
  - law_top_scores_near_termination_require_extra_artifact_screening
  - metric_hierarchy_family:
  - law_residual_capacity_is_not_a_primary_proxy_for_full_score
  - law_total_crack_surface_is_helpful_but_non_sovereign
  - law_cleanliness_is_a_gatekeeper_but_not_a_complete_objective
- main_failure_patterns:
  - loss of admissible main-path interaction through overblocking or bypass
  - mechanism drift caused by small placement or validity changes
  - misclassification of secondary fracture without FEM support
  - overreading a single metric such as crack surface, residual capacity, or edge penalty
- agent_use:
  - Use the four laws as auditable screening laws and ablation logic.
  - Translate observations into mechanics categories, not geometry templates.
  - Prefer matched falsification tests over verbal mechanism narratives.

## Phase-2 Campaign Contract

- active_phase2_standard:
  - Use the supplied reinterpreted Phase-1 evidence as the active Phase-2 standard; old Phase-1 labels are provenance only.
- campaign_rules:
  - Before promoting any mechanism claim, verify boundary/rule validity and classify the fracture pattern under the secondary_fracture_classification_policy.
  - When comparing candidates, control for realized interaction field: interior placement, corridor overlap, and boundary distance.
  - Use matched FEM ablations to test whether observed gains come from guided interaction, placement, secondary-fracture mechanics, or metric tradeoffs.
  - Do not optimize directly for cluster count, residual_load_capacity, total_crack_surface, off_path_penalty, or edge_artifact_score in isolation.
- minimum_evidence_for_mechanism_claim:
  - validity status under Phase-2 rules
  - fracture-path interpretation
  - objective_value comparison against matched controls
  - supporting score-term pattern
  - at least one falsification-oriented ablation
