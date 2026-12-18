# Scripts

- [`validate_environment.py`](validate_environment.py) — verifies `metalloenzyme-optimization` layout, `config/tasks/<TASK-ID>.json` and `runs/<TASK-ID>/<RUN-ID>/resolved_config.json` separation, `run.json` provenance, 6-component artifact naming and SHA-256 checksums, four-stage `evaluation.json`, file hygiene, and internal Markdown links.

Run from the `metalloenzyme-optimization/` root:

```bash
python3 -B scripts/validate_environment.py
```
