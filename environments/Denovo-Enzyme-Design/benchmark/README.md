# Benchmarks

```text
benchmark/
├── README.md
├── definitions/
│   └── TASK-001.md … TASK-017.md
├── reference_data/
│   └── TASK-001/ … TASK-017/reference.md
└── evaluation/
    ├── README.md
    └── TASK-002/ … TASK-017/comparisons/
```

- [`definitions/`](definitions/) contains the benchmark definition for each stable task ID (`TASK-001`–`TASK-017`).
- [`reference_data/`](reference_data/) contains retained published reference material (`TASK-001` through `TASK-017`).
- [`evaluation/`](evaluation/README.md) contains task-level comparison reports linking run configurations, results, and run-level `evaluation.json` records.
- Run-specific `benchmark_comparison.csv` tables remain with the corresponding result under `../results/<task-id>/<run-id>/`.

Benchmark definitions do not by themselves establish scientific validation or experimental performance.
