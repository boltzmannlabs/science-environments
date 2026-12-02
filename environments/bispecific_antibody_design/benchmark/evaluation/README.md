# Benchmark Evaluation

Run-linked comparisons use the following layout:

```text
evaluation/
├── README.md
└── <TASK-ID>/
    └── <RUN-ID>/
        ├── comparison.md
        ├── benchmark_comparison.csv
        └── provenance.json
```

`comparison.md` explains findings and limitations. The CSV identifies source and executed values, units, molecular scope, evaluated counts, uncertainty and comparability. `provenance.json` links the original run, configuration, result artifacts and checksums.

Create comparisons from actual calculations. Add `<TASK-ID>/cross_run/` when multiple runs support a comparison, preserving their methods and selection populations. Keep molecular outputs in `results/<TASK-ID>/<RUN-ID>/` and execution records in `runs/<TASK-ID>/<RUN-ID>/`.

[Benchmark structure](../README.md) · [Run structure](../../runs/README.md) · [Result structure](../../results/README.md)
