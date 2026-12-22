# Scripts

Shared utilities for construct preparation, execution, analysis and reporting belong here. Keep scripts specific to one execution under `runs/<task-name>/<RUN-ID>/code/`; reusable scientific functions belong under [src](../src/README.md).

[validate_specification.py](validate_specification.py) checks task/benchmark identities, naming, configuration-layout documentation, relative links and published-reference consistency using only the Python standard library. Run it from the repository root:

```bash
python environments/bispecific_antibody_design/scripts/validate_specification.py
```
