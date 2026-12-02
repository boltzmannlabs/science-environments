# Benchmark evaluation

Comparisons are organized by task:

```text
evaluation/
├── README.md
└── <task_id>/
    └── cross_run/
        ├── specialist_vs_reference.md
        ├── agent_scientist_vs_reference.md
        ├── agent_scientist_vs_specialist.md
        ├── figures/
        └── supporting tables and provenance
```

Include Agent Scientist and cross-mode reports where the task has recorded scientific runs in both modes. The task folder also contains source references, run coverage, reusable report sections and artifact checksums.

Keep molecular outputs in `results/<task_id>/<run_id>/` and execution records in `runs/<task_id>/<run_id>/`.

[Benchmark structure](../README.md) · [Result structure](../../results/README.md)
