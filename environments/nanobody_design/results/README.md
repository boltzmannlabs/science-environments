# Results

Store outputs under their task and execution IDs:

```text
results/
├── README.md
└── <task_id>/
    └── <run_id>/
        ├── REPORT.md
        ├── provenance.json
        └── available scientific outputs
```

`REPORT.md` explains the results and links the supporting files. `provenance.json` records their identities and checksums. Outputs may include candidate and shortlist CSVs, FASTA sequences, metrics, benchmark tables, structures and raw tool results.

Keep outputs linked to the corresponding [run](../runs/README.md) and [configuration](../config/README.md). Task-level comparisons belong under [benchmark/evaluation](../benchmark/evaluation/README.md).
