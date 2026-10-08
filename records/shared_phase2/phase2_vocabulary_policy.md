# Phase-2 Vocabulary Policy

Keep Phase-2 agent-facing language consistent with the multi-law design objective. Phase 1 remains valid single-mechanism exploration evidence; Phase 2 converts it into transferable mechanics language and testable design roles.

- Phase-1 framing: Phase 1 is single-mechanism exploration evidence, not obsolete or invalid evidence.
- Agent instruction: Use Phase-2 preferred terms in active design reasoning. Do not instruct the backend to replay a champion unless exact_replay is explicitly requested with exact source paths. Treat off-path/daughter/branched fracture as valid fracture-pattern evidence unless a hard boundary/support/rule event is shown.

## Preferred Terms

- `cycle_reference`: Latest accepted valid design in the current Phase-2 campaign; used for local refinement.
- `campaign_champion_reference`: Best accepted valid design in the current Phase-2 campaign; used for campaign-level learning.
- `recalled_historical_reference`: Prior evidence shown to the agent for comparison only, not a generated FEM row.
- `in_subspace_diagnostic_control`: A current-cycle constructed comparison variant used to test the declared subspace or DOF. It is not the historical champion unless exact_replay is explicitly requested.
- `exact_replay`: Rare explicit rerun mode requiring exact source design/FEM inputs.
- `primary_law_probe`: Constructed current-cycle FEM variant testing the primary productive law role.
- `secondary_law_probe`: Constructed current-cycle FEM variant testing a secondary productive law role.
- `ablation`: Constructed current-cycle FEM variant removing or weakening a stated ingredient.
- `diagnostic_control`: Constructed current-cycle FEM variant used for in-subspace interpretation.
- `valid_fracture_pattern`: Normal fracture evidence, including branched/off-path/daughter/projected-through paths.
- `hard_boundary_or_rule_event`: Protected/support/boundary-region fracture or explicit game-rule violation.
- `fracture_pattern_tradeoff`: A score/FEM tradeoff caused by fracture morphology, not a categorical failure.

## Restricted Active-Instruction Terms

- `champion_control` -> Use recalled_historical_reference for prior evidence, or in_subspace_diagnostic_control for a constructed current-cycle comparison.
- `champion replay` -> Use exact_replay only when explicit exact source paths are supplied; otherwise use recalled_historical_reference.
- `nearest-valid replay` -> Use in_subspace_diagnostic_control and state how the constructed comparator differs from the recalled reference.
- `nearest valid replay` -> 
- `contamination` -> Use hard_boundary_or_rule_event only when protected/support/boundary/rule evidence exists.
- `dirty` -> Use valid_fracture_pattern or fracture_pattern_tradeoff.
- `clean requirement` -> Use an explicit score/FEM criterion; do not make clean fracture morphology a default requirement.
- `off-path artifact` -> Use valid_fracture_pattern unless hard_boundary_or_rule_event evidence exists.

## Allowed Contexts

- original Phase-1 wording/provenance fields
- completed debug artifact quotations
- this vocabulary policy's term-replacement table
- human audit discussion explicitly labeling a term as legacy wording
