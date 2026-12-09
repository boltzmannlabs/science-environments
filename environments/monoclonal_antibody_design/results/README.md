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

Each run directory contains a machine-readable [`evaluation.json`](../config/schemas/evaluation.schema.json) and a companion `evaluation_report.md` with per-stage score justifications, explicit evidence limitations, and relative links to supporting repository files. See [EVALUATION_INDEX.md](EVALUATION_INDEX.md) for the full 118-run index.

- **Evaluation method & attribution:** Recorded in each `evaluation_report.md` and [EVALUATION_INDEX.md](EVALUATION_INDEX.md) (`AI`, `SME`, or `AI_SME`; current 118-run set: method `AI`, evaluator `Nagajyothi12345`) while keeping `evaluation.json` strictly minimal per the repository schema.
- **Meaning of `evaluation_status: "completed"`:** In `evaluation.json`, `evaluation_status: "completed"` means **all four stages were assessed from available repository evidence** (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully — the scientific run's execution state is recorded separately in `provenance.json` (`execution_status`: `completed` or `partial`) and reflected in the `workflow_execution` and `outcome` scores.

Validate all evaluation records (with mandatory `jsonschema` validation), report justifications, and evidence links with:

```bash
python3 environments/monoclonal_antibody_design/scripts/validate_evaluations.py
```

Keep outputs linked to the corresponding [run](../runs/README.md) and [configuration](../config/README.md). Task-level comparisons belong under [benchmark/evaluation](../benchmark/evaluation/README.md).
