# Core Mechanics Textbook Audit

This is a human-facing audit. It must not be loaded into agent prompts automatically.

```json
{
  "artifact_role": "human_audit",
  "audience": "human",
  "can_feed_agent": false,
  "protocol": "tetris52_phase2_core_mechanics_textbook_audit_v1"
}
```

## Checks

- compact law count <= 4: `True`
- every law has standard mechanics terms: `True`
- every law has game-observable signatures: `True`
- every law has falsification tests: `True`
- secondary-fracture evidence/classification warning present: `True`
- secondary-fracture classification policy present: `True`
- secondary-fracture policy requires FEM evidence: `True`
- secondary-fracture policy avoids design templates: `True`
- secondary-fracture policy origin: `agent_authored`

## Validation Errors

- none

## Core Laws

- `core_law_guided_main_path_interaction`: Guided main-crack interaction dominates simple obstruction / `high`
- `core_law_realized_interaction_field`: Realized interaction field and placement are first-order mechanics variables / `high`
- `core_law_secondary_fracture_requires_mechanics_classification`: Secondary fracture is evidence, not a verdict / `high`
- `core_law_metric_hierarchy_for_fracture_mechanics`: Metrics are diagnostic readouts with a strict hierarchy / `high`
