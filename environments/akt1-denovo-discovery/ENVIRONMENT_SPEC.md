# Environment specification — akt1-denovo-discovery

## Identifiers

| Identifier | Value |
| --- | --- |
| Repository task ID | `TASK-001` |
| Source task ID | `independent_akt1_denovo_discovery` |
| Run ID | `RUN-001` |
| Target | Human AKT1 (Protein Kinase B alpha), CHEMBL4282 |
| Environment directory | `environments/akt1-denovo-discovery/` |
| Branch | `shravani-therapeutics` |
| Owner / author | [Shravaniipagare](https://github.com/Shravaniipagare) |

The two task identifiers refer to the same task and are kept distinct for
repository organization, following the convention of
`environments/alkali-electrolyte-discovery`.

## Results folder structure

```
results/
└── TASK-001/
    └── RUN-001/
        ├── REPORT.md
        ├── provenance.json
        ├── artifacts/
        └── evaluation.json
```

## Evaluation framework

Each of the four evaluation stages has one binary classification result and one
regression score between 0 and 10. No sub-scores.

| Evaluation stage      | Classification            | Regression |
| --------------------- | ------------------------- | ---------- |
| Hypothesis generation | Valid / Invalid           | 0–10       |
| Workflow planning     | Correct / Incorrect       | 0–10       |
| Workflow execution    | Successful / Unsuccessful | 0–10       |
| Outcome               | Accepted / Rejected       | 0–10       |

`evaluation.json` format:

```json
{
  "task_id": "TASK-001",
  "run_id": "RUN-001",
  "evaluation_status": "completed",
  "hypothesis_generation": {
    "classification": 1,
    "regression": 8.0
  },
  "workflow_planning": {
    "classification": 1,
    "regression": 8.5
  },
  "workflow_execution": {
    "classification": 1,
    "regression": 8.0
  },
  "outcome": {
    "classification": 0,
    "regression": 6.0
  }
}
```

- Classification: 0 = Fail, 1 = Pass.
- Regression: 0 = Completely incorrect, 10 = Fully correct.
- Classification and regression are evaluated independently against predefined
  scientific criteria.
- Use `null` for evaluations that could not be performed.
- The format is minimal, machine-readable and suitable for post-training.
- The existing repository folder structure remains unchanged.

The values above are the owner's (Shravaniipagare's) evaluation of this run and
are stored verbatim in
[results/TASK-001/RUN-001/evaluation.json](results/TASK-001/RUN-001/evaluation.json).

## Acceptance thresholds (frozen before execution)

These are the preferred requirements from the source task prompt. They were
never relaxed during the investigation.

| Requirement | Threshold |
| --- | --- |
| Molecular weight | 150–500 Da |
| Heavy atoms | 15–45 |
| H-bond donors | 0–5 |
| H-bond acceptors | 0–10 |
| LogP | 0–5 |
| Rotatable bonds | 0–10 |
| TPSA | 20–140 Å² |
| QED | ≥ 0.5 |
| Lipinski Rule of Five | compliant (preferred) |
| Veber criteria | compliant (preferred) |
| Reference bioactivity | pChEMBL ≥ 6 (≈ IC₅₀ ≤ 1 µM) |
| Predicted pIC₅₀ | ≥ 6 (preferred) |
| Predicted activity probability | ≥ 0.70, if calibrated |
| Docking score | ≤ −8.0 kcal/mol (preferred) |
| Cognate redocking RMSD | ≤ 2.0 Å (mandatory gate before candidate docking) |
| Exact-structure novelty | 100% of shortlisted candidates absent from reference collection |
| Max Tanimoto to a reference | < 0.4 preferred; 0.4–0.6 reported separately |
| Raw generated samples | ≥ 10,000 where feasible |

## Provenance and artifact policy

- Every artifact in `results/TASK-001/RUN-001/artifacts/` is stored under the
  name `<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>` (repository-mandatory component order per the repository README; original filenames retained in the `original_filename` metadata field) and is recorded in
  `provenance.json` with its full SHA-256, byte count, original workspace path
  and timestamp.
- Datasets are hashed in `runs/TASK-001/RUN-001/input/manifest.json`; the data
  files themselves remain in the original workspace (see MIGRATION.md).
- `scripts/verify_archived_run.py` re-checks all of the above without replaying
  the run — a read-only integrity and consistency check against recorded
  values; it does not recompute coordinate-derived RMSD from pose structures,
  re-run docking, or re-execute the original models.
  `tests/test_verify_archived_run.py` covers the passing baseline plus failure
  modes (corrupted artifact hashes, missing files, inconsistent task/run IDs,
  incorrect artifact mappings, invalid evaluation values) on temporary copies.
- Computational predictions are labelled as predictions throughout; no
  experimental AKT1 inhibition is claimed anywhere in this environment.
