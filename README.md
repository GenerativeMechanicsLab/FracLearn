# FracLearn

### Learning from fracture: Teaching language models to design through physical experience

<p align="center">
  <strong>Bo Ni</strong><br>
  Carnegie Mellon University<br>
  <a href="https://genmechlab.org/">GenMech Lab</a>, independent research initiative
</p>

<p align="center">
  <img alt="Manuscript in preparation" src="https://img.shields.io/badge/status-manuscript%20in%20preparation-21449B">
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/python-%E2%89%A53.10-2A9D8F">
  <img alt="Archived replay needs no API or FEM" src="https://img.shields.io/badge/replay-no%20API%20or%20FEM-E9A23B">
  <img alt="License CC BY-NC-ND 4.0" src="https://img.shields.io/badge/license-CC%20BY--NC--ND%204.0-6A4C93">
</p>

How can language models learn to optimize physical designs through experience?
FracLearn is an experience-abstraction-generalization framework evaluated in a
deliberately unfamiliar, Tetris-inspired fracture game. The model proposes
architectures and learns from simulated fracture responses. Experience records
the physical consequences of design decisions; abstraction distills them into
conditional mechanics principles; and generalization tests those principles in
new architectures. Across campaigns, structured physical feedback supports
progressive refinement and recovery through hypothesis revision, producing a
best composite score 11.0% above the experience-stage record. Learning occurs
through retained knowledge and evolving decisions while model weights remain
fixed.

<p align="center">
  <img src="assets/figures/fraclearn_framework_figure1.png" width="820"
       alt="FracLearn experience, abstraction, and generalization framework">
</p>

## See FracLearn in action

### 1. Play the Tetris-inspired fracture game

<p align="center">
  <img src="assets/figures/fraclearn_fracture_preview.gif" width="800"
       alt="FracLearn uses physical experience to build, test, score, and learn from a Tetris-inspired fracture design">
</p>

One complete learning loop connects a prior lesson to construction of a
13-tetromino architecture, an archived surfing-fracture test, multidimensional
scoring, and reflection toward the next design. The illustrated case scores
0.6566, 11.0% above the Stage I record.

*The assembly order and lesson labels are explanatory summaries. The design,
loading history, FEM states, score, and cycle records are archived evidence;
see [Supplementary media](docs/SUPPLEMENTARY_MEDIA.md).*

### 2. Learn from experience

<p align="center">
  <img src="assets/figures/fraclearn_stage_story.gif" width="800"
       alt="FracLearn progresses from Stage I physical experience through abstraction to Stage II generalization and completes the four-part FracLearn framework">
</p>

Repeated play becomes an experience-abstraction-generalization curriculum.
Motif-focused campaigns accumulate physical evidence, cross-campaign
abstraction organizes it into conditional mechanics knowledge, and Stage II
tests that knowledge through transfer, refinement, and recovery. The closing
puzzle summarizes the integration of a language model with physical experience,
mechanistic reasoning, and design capability.

## What the experiments show

- **Experience:** Six Stage I campaigns evaluated 270 architectures. The mean
  cycle-best score increased by 16.2%, and every campaign finished above its
  first-cycle best.
- **Abstraction:** Cross-campaign comparison produced four conditional
  mechanics entries with supporting evidence, limits, predicted signatures,
  and proposed tests.
- **Generalization:** Three of four principal Stage II campaigns surpassed the
  Stage I record, with a best improvement of 11.0%.
- **Matched control:** With learned prior mechanics removed, feedback alone did
  not improve the initial result over three cycles.

## Replay the paper

The executed notebooks are the recommended entry point. They reconstruct the
paper-facing analyses directly from immutable archived records.

| Notebook | Question replayed |
|---|---|
| [Stage I: grounded experience and abstraction](notebooks/01_stage_I_grounded_experience.ipynb) | How do motif-focused campaigns accumulate fracture experience, refine a design, and support conditional mechanics abstraction? |
| [Stage II: rule-guided learning](notebooks/02_stage_II_rule_guided_learning.ipynb) | How are earlier lessons transferred, refined beyond the Stage I record, revised after failure, and compared with the no-prior control? |

No API key, model account, cluster scheduler, or FEM executable is required.
The notebooks only read records included in this repository.

```bash
git clone https://github.com/GenerativeMechanicsLab/FracLearn.git
cd FracLearn
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[replay]"
jupyter lab notebooks/
```

## Code, data, and verification

This repository prioritizes transparent replay of the reported experiments.
Its principal components are:

| Path | Contents |
|---|---|
| `notebooks/` | Executed, manuscript-aligned Stage I and Stage II replays |
| `records/campaigns/` | Cycle plans, decisions, feedback, reflections, and retained memory |
| `records/tables/` | Learning curves and complete archived score records |
| `records/fem_evidence/` | Selected architectures, fracture histories, crack maps, and mesh-resolved evidence |
| `records/game_validation/` | Homogeneous fracture benchmarks and the dimensional-conventions audit |
| `src/` | Reference agent, harness, compiler, selection, scoring, and audit implementation |
| `assets/` | Paper-facing plots and supplementary-media metadata |
| `manifests/` | Provenance, checksums, and documented path-only export transformations |

See the [Campaign guide](docs/CAMPAIGN_GUIDE.md),
[Data dictionary](docs/DATA_DICTIONARY.md), and
[Reproducibility guide](docs/REPRODUCIBILITY.md) for details.

Running a new live campaign additionally requires an external language-model
service and the FracLearn FEM backend. Large element trajectories and the full
supplementary movies are distributed separately. Verify the archive with:

```bash
python scripts/verify_records.py
python -m unittest discover -s tests -v
```

## Citation and license

The software citation is provided in [`CITATION.cff`](CITATION.cff). The paper
citation will be added when the preprint becomes available. FracLearn is
released under the
[Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International
license](LICENSE).

## Contact

**Bo Ni**<br>
Carnegie Mellon University<br>
[GenMech Lab](https://genmechlab.org/), a personal research initiative<br>
[nibo@cmu.edu](mailto:nibo@cmu.edu)
