# Runs

```text
runs/<task-id>/<run-id>/
├── input_manifest.json
├── workflow.md
├── inputs/
│   ├── raw/
│   └── processed/
├── code/
└── logs/
```

Include only input groups containing real files. `inputs/raw/` holds original scientific inputs; `inputs/processed/` holds final prepared inputs used by the workflow. Ambiguous or intermediate input files are removed rather than relocated into logs.

`input_manifest.json` identifies the retained inputs and checksums. `workflow.md` explains the performed workflow. `code/` retains scientific scripts, static code configuration and package directories with their relative imports intact. Existing execution logs remain in their previous `logs/` structure. Scientific outputs belong in `results/<task-id>/<run-id>/`.

Compact configurations under `config/tasks/<task-id>/<run-id>.json` identify the task, run, model and subagent mode. Execution status and scientific findings are recorded with the results.

Run names keep their short tool label and verified date/time/session suffix.

[Configuration](../config/README.md) · [Results](../results/README.md)
