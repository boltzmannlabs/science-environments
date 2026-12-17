# Benchmarks

```text
benchmark/
├── README.md
├── definitions/
│   └── TASK-001.md … TASK-007.md
├── reference_data/
│   └── TASK-001/ … TASK-007/reference.md
└── evaluation/
    ├── README.md
    └── TASK-002/ … TASK-007/comparisons/
```

- [`definitions/`](definitions/) contains the benchmark definition for each stable task ID (`TASK-001`–`TASK-007`).
- [`reference_data/`](reference_data/) contains retained published reference material ([`TASK-001`](reference_data/TASK-001/reference.md), [`TASK-002`](reference_data/TASK-002/reference.md), [`TASK-003`](reference_data/TASK-003/reference.md), [`TASK-004`](reference_data/TASK-004/reference.md), [`TASK-005`](reference_data/TASK-005/reference.md), [`TASK-006`](reference_data/TASK-006/reference.md), [`TASK-007`](reference_data/TASK-007/reference.md)).
- [`evaluation/`](evaluation/README.md) contains task-level comparison reports linking run configurations, results, and run-level `evaluation.json` records.
- Run-specific `benchmark_comparison.csv` tables remain with the corresponding result under `../results/<task-id>/<run-id>/`.

Benchmark definitions do not by themselves establish scientific validation or experimental performance.
