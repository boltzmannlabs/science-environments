# Configuration

```text
config/
├── README.md
├── environment.yaml
├── schemas/
│   ├── generation.schema.json
│   ├── protocol.schema.json
│   └── request.schema.json
├── shared/
│   ├── homodimer.request.example.json
│   └── request.example.json
└── tasks/
    └── <TASK-ID>.json
```

- `environment.yaml` defines the environment-wide execution policy, stage contracts, budgets and qualification boundaries.
- `schemas/` holds JSON Schemas for request, generation-profile and reaction-protocol validation.
- `shared/` holds schema-valid example requests for monomer and homodimer targets.
- `tasks/<TASK-ID>.json` stores task-level configurations (`CFG-TASK-XXX`), while run-specific resolved configurations (`resolved_config.json`) live under `runs/<TASK-ID>/<run-id>/` alongside `run.json` and `input_manifest.json`.

Keep secrets, tokens and signed URLs out of committed configurations. Existing token usage records are retained from verified session logs without fabricating missing values.

[Run structure](../runs/README.md) · [Result structure](../results/README.md) · [Task catalogue](../tasks/README.md)
