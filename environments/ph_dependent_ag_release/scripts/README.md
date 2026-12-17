# Scripts

- [`validate_environment.py`](validate_environment.py) — verifies environment directory structure, `config/tasks/<TASK-ID>.json` and `runs/<TASK-ID>/<RUN-ID>/resolved_config.json` separation, `run.json` timestamp ordering, 6-component artifact naming and SHA-256 provenance, four-stage `evaluation.json` schemas, and internal Markdown links.

Run from the `ph_dependent_ag_release/` root:

```bash
python3 -B scripts/validate_environment.py
```
