# Campaign guide

## Stage I: grounded experience collection

Stage I contains six independent campaigns (`c000` through `c005`), each with
three cycles. The agent proposed fracture-control motifs, the compiler generated
bounded design variants, and FEM supplied the quantitative outcome. Campaign
memory retained observations and reflections within each campaign.

The Stage I replay shows all six learning curves and their mean trajectory. It
then follows Campaign 1 (`c000`) from its first-batch leader to its campaign
best to show feedback-driven refinement. The four mechanics principles in the
shared textbook are replayed as the cross-campaign abstraction product.
Campaign 4 (`c003`) cycles 2 and 3 are retained as a separate
crack-reinforcement comparison used in Supplementary Movie S1.

## Stage II: abstraction and rule-guided design

Stage II begins from shared mechanics knowledge abstracted from Stage I, while
each campaign develops its own within-campaign history. The selected records
serve complementary evidentiary roles:

| Manuscript name | Archive lineage | Paper-facing role |
|---|---|
| Stage II Campaign 1 | `p2_c008` | Immediate benchmark-capable transfer |
| Stage II Campaign 2 | `p2_c009` | Low-to-high iterative learning trajectory |
| Stage II Campaign 3 | `p2_c006` continued as `p2_c015` | Cumulative refinement, failure, and recovery |
| Stage II Campaign 4 | `p2_c014` | Immediate transfer followed by additional exploration |

`p2_c015/s000-s005` duplicates the preserved `p2_c006` history and is counted
only once in manuscript statistics. The archive retains both identifiers for
provenance. Supplementary Movie S2 compares `p2_c006/s005`,
`p2_c015/s006`, and `p2_c015/s007`.

## Matched no-prior control

`p2_control_no_prior_001` uses the same Stage II task, scoring, model family,
FEM budget, and within-campaign feedback structure. It removes the raw
random-cluster examples and the learned Stage I/Stage II mechanics textbook,
retaining only generic task, validity, and scoring information. It tests the
sample-efficiency contribution of structured prior mechanics knowledge; it is
not a comparison with a different language model.

Campaign-to-cycle values are in `records/tables/`. Cycle-level plans, decisions,
updates, and audits are in `records/campaigns/`.
