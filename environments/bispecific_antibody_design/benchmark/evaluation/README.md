# Benchmark Evaluation

Run-linked comparisons use the following layout:

```text
evaluation/
├── README.md
└── <task_id>/
    └── <run_id>/
        ├── comparison.md
        ├── benchmark_comparison.csv
        └── provenance.json
```

`comparison.md` explains findings and limitations. The CSV identifies source and executed values, units, molecular scope, evaluated counts, uncertainty and comparability. `provenance.json` links the original run, configuration, result artifacts and checksums.

Create comparisons from actual calculations. Add `<task_id>/cross_run/` when multiple runs support a comparison, preserving their methods and selection populations. Keep molecular outputs in `results/<task_id>/<run_id>/` and execution records in `runs/<task_id>/<run_id>/`.

[Benchmark structure](../README.md) · [Run structure](../../runs/README.md) · [Result structure](../../results/README.md)
