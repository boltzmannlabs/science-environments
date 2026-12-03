# Benchmark evaluation

Comparisons are organized by task:

```text
evaluation/
├── README.md
└── <task-id>/
    └── comparisons/
        ├── specialist_vs_reference.md
        ├── agent_scientist_vs_reference.md
        └── agent_scientist_vs_specialist.md
```

Include Agent Scientist and cross-mode reports where the task has recorded scientific runs in both modes. Source run configurations and results are linked within each report.

Keep molecular outputs in `results/<task-id>/<run_id>/` and execution records in `runs/<task-id>/<run_id>/`.

[Benchmark structure](../README.md) · [Result structure](../../results/README.md)
