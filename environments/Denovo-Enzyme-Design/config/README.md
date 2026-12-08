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
    └── <TASK-ID>/
        └── <run-id>.json
```

- `environment.yaml` defines the environment-wide execution policy, stage contracts, budgets and qualification boundaries.
- `schemas/` holds JSON Schemas for request, generation-profile and reaction-protocol validation.
- `shared/` holds schema-valid example requests for monomer and homodimer targets.
- `tasks/<TASK-ID>/<run-id>.json` stores compact, versioned run configuration profiles linking task ID, run ID, model/session metadata, tool versions, parameters, inputs and outputs. The filename uses the same canonical run ID as the corresponding `runs/<TASK-ID>/<run-id>/` and `results/<TASK-ID>/<run-id>/` directories.

Keep secrets, tokens and signed URLs out of committed configurations. Existing token usage records are retained from verified session logs without fabricating missing values.

[Run structure](../runs/README.md) · [Result structure](../results/README.md) · [Task catalogue](../tasks/README.md)
