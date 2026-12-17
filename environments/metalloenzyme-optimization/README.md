# Metalloenzyme Optimization

Standardized scientific environment for designing and optimizing metalloenzymes while explicitly enforcing metal identity, stoichiometry, oxidation/spin states, coordination geometry, and fail-closed physical validation gates.

Read [`ENVIRONMENT_SPEC.md`](ENVIRONMENT_SPEC.md) for the environment contract, [`STATUS.md`](STATUS.md) for current maturity, and [`MODELS_AND_TOOLS.md`](MODELS_AND_TOOLS.md) for verified model/tool provenance.

## Directory layout

```text
metalloenzyme-optimization/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── config/
│   ├── README.md
│   └── tasks/TASK-001.json
├── tasks/
│   ├── README.md
│   └── TASK-001-multicopper-laccase-turnover-optimization/task.md
├── runs/
│   ├── README.md
│   └── TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/
│       ├── run.json
│       ├── resolved_config.json
│       └── input_manifest.json
├── results/
│   ├── README.md
│   └── TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/
│       ├── REPORT.md
│       ├── provenance.json
│       ├── evaluation.json
│       └── artifacts/
├── scripts/
│   ├── README.md
│   └── validate_environment.py
└── benchmark/
    ├── README.md
    ├── definitions/TASK-001.md
    ├── reference_data/TASK-001/reference.md
    └── evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md
```

## Task catalogue

| Task ID | Objective | Execution status | Results |
| --- | --- | --- | --- |
| [`TASK-001`](tasks/TASK-001-multicopper-laccase-turnover-optimization/task.md) | Multicopper laccase (`baLAC`) ABTS turnover optimization | `partial` (stopped at WT TNC gate) | [REPORT.md](results/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/REPORT.md) · [evaluation.json](results/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/evaluation.json) · [comparison](benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md) |

## Validation

Run from the `metalloenzyme-optimization/` root:

```bash
python3 -B scripts/validate_environment.py
```
