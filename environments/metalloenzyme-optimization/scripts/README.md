# Scripts

- [`validate_environment.py`](validate_environment.py) — verifies environment layout, `config/tasks/TASK-001.json` and `runs/TASK-001/<RUN-ID>/resolved_config.json` separation, `run.json` execution provenance (`code_commit`, `model`, `tools`), 6-component artifact naming and SHA-256 checksums, four-stage `evaluation.json`, file hygiene, and internal Markdown links.

Run from the `metalloenzyme-optimization/` root:

```bash
python3 -B scripts/validate_environment.py
```
