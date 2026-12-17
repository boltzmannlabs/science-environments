# Benchmark evaluation

Task-level benchmark comparisons are organized by stable task ID:

```text
evaluation/
├── README.md
└── <task-id>/
    └── comparisons/
        └── agent_scientist_vs_reference.md
```

Each comparison report links the corresponding task benchmark definition, run configuration, run metadata, result report, and run-level `evaluation.json`. Molecular outputs remain under `results/<task-id>/<run-id>/` and execution records remain under `runs/<task-id>/<run-id>/`.

Available comparisons:

- [`TASK-002`](TASK-002/comparisons/agent_scientist_vs_reference.md) — cysteine hydrolase design (`run_001_rfd2_mpnn_placer_20261203_093411_ddb46a`)
- [`TASK-003`](TASK-003/comparisons/agent_scientist_vs_reference.md) — serine hydrolase multistate assessment (`run_001_rfd3_mpnn_enzymes_20261203_105002_087ce0`)
- [`TASK-004`](TASK-004/comparisons/agent_scientist_vs_reference.md) — Riff-Diff retro-aldolase design (`run_001_rfd_mpnn_esmfold_openmm_pyscf_20261203_105133_70c337`)
- [`TASK-005`](TASK-005/comparisons/agent_scientist_vs_reference.md) — Riff-Diff MBHase design (`run_001_rfd_mbhase_arrays_ab_20261203_105350_26bb31`)
- [`TASK-006`](TASK-006/comparisons/agent_scientist_vs_reference.md) — Kemp eliminase retention & EVB (`run_001_openmm_q6_kemp_md_evb_20261203_105448_1eeff7`)
- [`TASK-007`](TASK-007/comparisons/agent_scientist_vs_reference.md) — Kemp elimination reaction-surface assessment (`run_20261203T105711Z`)

[Benchmark structure](../README.md) · [Result structure](../../results/README.md)
