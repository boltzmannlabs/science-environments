# Results

Scientific outputs belong under their task and run IDs:

```text
results/
├── README.md
└── <task-name>/
    └── <RUN-ID>/
        ├── REPORT.md
        ├── provenance.json
        └── available scientific outputs
```

`REPORT.md` explains findings, control comparisons and limitations. `provenance.json` records task/run/configuration identities, output paths and checksums. Outputs may include sequences, structures, candidate/metric tables, pairing states and native tool results; retain consistent candidate IDs.

Link the original [run](../runs/README.md) and [configuration](../config/README.md). Comparisons belong under [benchmark evaluation](../benchmark/evaluation/README.md), with published and computed values separately identified.
