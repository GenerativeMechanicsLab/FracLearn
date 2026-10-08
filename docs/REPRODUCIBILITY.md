# Reproducibility

## Replay boundary

The two notebooks reproduce paper-facing plots and comparisons from immutable
campaign and FEM records. Replay does not call a language model, regenerate a
design, select a new batch, or run a finite-element calculation. Consequently,
it needs neither an API key nor access to the original computing environment.

## Environment

Python 3.10 or newer is required. A local environment can be prepared with:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[replay]"
```

Launch the notebooks from the repository root:

```bash
jupyter lab notebooks/
```

Both notebooks locate `records/` relative to the repository root. The optional
`FRACLEARN_REPOSITORY_ROOT` environment variable may point to a relocated copy
of the release without embedding machine-specific paths in the notebooks.

## Integrity

`manifests/release_files.json` records the SHA-256 digest of every exported or
generated reader-facing file. Verify it with:

```bash
python scripts/verify_records.py
```

`manifests/provenance.json` records the source repository commits. Archived
scientific values are copied without numerical rescaling. When an archived
record contained a machine-local source path, only that path string was
replaced by a logical `archive://` identifier; both hashes are recorded in
`manifests/export_transformations.json`.

## Live campaigns

The source packages under `src/` preserve the reported agent and harness logic.
Live execution is not the default reproduction route because it also requires
an external model service and a compatible FracLearn FEM installation. The
archived records remain the authoritative evidence for the reported campaigns.
