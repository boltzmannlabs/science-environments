# Results

Store outputs under their task and execution IDs:

```text
results/
├── README.md
├── EVALUATION_INDEX.md
└── <task-id>/
    └── <run_id>/
        ├── REPORT.md
        ├── provenance.json
        ├── evaluation.json
        ├── evaluation_report.md
        └── available scientific outputs
```

`REPORT.md` explains the results and links the supporting files. `provenance.json` records their identities, checksums, and the underlying scientific run's `execution_status` (`completed` or `partial`). Outputs may include candidate and shortlist CSVs, FASTA sequences, metrics, benchmark tables, structures and raw tool results.

## Four-stage evaluation records

Each run directory contains a machine-readable [`evaluation.json`](../config/schemas/evaluation.schema.json) and a companion `evaluation_report.md` with stage-by-stage score justifications linked to repository evidence. See [EVALUATION_INDEX.md](EVALUATION_INDEX.md) for the full 118-run index.

> **Meaning of `evaluation_status: "completed"`:** In `evaluation.json`, `evaluation_status` records whether the **evaluation itself** was completed (`"completed"` when all four stages have non-null `classification` and `regression` scores; `"partial"` when any stage is `null`). It does **not** imply that the underlying scientific run succeeded or finished — the scientific run's execution state is recorded separately in `provenance.json` (`execution_status`: `completed` or `partial`) and reflected in the `workflow_execution` and `outcome` scores.

Validate all evaluation records, report justifications, and evidence links with:

```bash
python3 environments/monoclonal_antibody_design/scripts/validate_evaluations.py
```

Keep outputs linked to the corresponding [run](../runs/README.md) and [configuration](../config/README.md). Task-level comparisons belong under [benchmark/evaluation](../benchmark/evaluation/README.md).
