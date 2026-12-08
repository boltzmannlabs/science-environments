# Source

Execution and analysis code per task and run: `src/<task-id>/<run-id>/`.

Historical runs keep their original code trees (including patched tooling environments under `src/TASK-001/run_001_final/tooling/`, which must not be moved because scripts reference them by path). The non-MD runs keep their analysis and preparation scripts with task-local `tooling/python_deps`.
