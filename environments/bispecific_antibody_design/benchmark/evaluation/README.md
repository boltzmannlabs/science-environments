# Benchmark Evaluation

Run-linked comparisons use the following layout:

```text
evaluation/
├── README.md
└── <task-name>/
    └── <RUN-ID>/
        ├── comparison.md
        ├── benchmark_comparison.csv
        └── provenance.json
```

`comparison.md` explains findings and limitations. The CSV identifies source and executed values, units, molecular scope, evaluated counts, uncertainty and comparability. `provenance.json` records the associated task ID and links the original run, configuration, result artifacts and checksums. Use the same task name as its benchmark-definition folder.

Create comparisons from actual calculations. Add `<task-name>/cross_run/` when multiple runs support a comparison, preserving their methods and selection populations. Keep molecular outputs in `results/<task-name>/<RUN-ID>/` and execution records in `runs/<task-name>/<RUN-ID>/`.

[Benchmark structure](../README.md) · [Run structure](../../runs/README.md) · [Result structure](../../results/README.md)
