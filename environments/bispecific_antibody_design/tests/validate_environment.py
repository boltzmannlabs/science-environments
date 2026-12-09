#!/usr/bin/env python3
"""Structural and traceability validation for bispecific_antibody_design."""
import os
import sys

ENV_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_NAME = os.path.basename(ENV_ROOT)

REQUIRED_TOP_DOCS = [
    "README.md",
    "ENVIRONMENT_SPEC.md",
    "STATUS.md",
    "MODELS_AND_TOOLS.md",
]

REQUIRED_MIRROR_DIRS = [
    "config/tasks",
    "runs",
    "results",
    "benchmark/definitions",
    "benchmark/evaluation",
]

REQUIRED_TASK_SECTIONS = [
    "## Description",
    "## Target",
    "## Design Constraints",
    "## Evaluation Metrics",
]


def main() -> int:
    errors = []

    for doc in REQUIRED_TOP_DOCS:
        p = os.path.join(ENV_ROOT, doc)
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            errors.append(f"Missing or empty top-level doc: {doc}")

    pub_csv = os.path.join(ENV_ROOT, "benchmark", "reference_data", "published_metrics.csv")
    if not os.path.isfile(pub_csv) or os.path.getsize(pub_csv) == 0:
        errors.append("Missing or empty benchmark/reference_data/published_metrics.csv")

    tasks_dir = os.path.join(ENV_ROOT, "tasks")
    tasks = sorted(
        d for d in os.listdir(tasks_dir)
        if os.path.isdir(os.path.join(tasks_dir, d)) and not d.startswith(".")
    )
    if not tasks:
        errors.append("No task directories found in tasks/")

    for sub in REQUIRED_MIRROR_DIRS:
        sp = os.path.join(ENV_ROOT, sub)
        if not os.path.isdir(sp):
            errors.append(f"Missing directory: {sub}")
            continue
        found = sorted(
            d for d in os.listdir(sp)
            if os.path.isdir(os.path.join(sp, d)) and not d.startswith(".")
        )
        missing = sorted(set(tasks) - set(found))
        extra = sorted(set(found) - set(tasks))
        if missing:
            errors.append(f"{sub} missing task dirs ({len(missing)}): {missing[:5]}")
        if extra:
            errors.append(f"{sub} has extra dirs not in tasks/: {extra[:5]}")

    for t in tasks:
        tp = os.path.join(tasks_dir, t, "task.md")
        if not os.path.isfile(tp):
            errors.append(f"Missing tasks/{t}/task.md")
        else:
            txt = open(tp, encoding="utf-8").read()
            for sec in REQUIRED_TASK_SECTIONS:
                if sec.lower() not in txt.lower():
                    errors.append(f"tasks/{t}/task.md missing section '{sec}'")

        rp = os.path.join(ENV_ROOT, "benchmark", "definitions", t, "reference.md")
        if not os.path.isfile(rp) or os.path.getsize(rp) == 0:
            errors.append(f"Missing or empty benchmark/definitions/{t}/reference.md")

    for doc in ["README.md", "tasks/README.md", "benchmark/definitions/README.md"]:
        dp = os.path.join(ENV_ROOT, doc)
        if not os.path.isfile(dp):
            errors.append(f"Missing index doc: {doc}")
            continue
        txt = open(dp, encoding="utf-8").read()
        missing_refs = [t for t in tasks if t not in txt]
        if missing_refs:
            errors.append(f"{doc} missing references to {len(missing_refs)} tasks: {missing_refs[:4]}")

    status_path = os.path.join(ENV_ROOT, "STATUS.md")
    if os.path.isfile(status_path):
        stxt = open(status_path, encoding="utf-8").read()
        if str(len(tasks)) not in stxt:
            errors.append(f"STATUS.md does not mention exact task count ({len(tasks)})")

    if errors:
        print(f"FAIL [{ENV_NAME}] ({len(errors)} errors):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"PASS [{ENV_NAME}]: {len(tasks)} tasks, 100% mirrored & validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
