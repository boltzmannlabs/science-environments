#!/usr/bin/env python3
"""Score an agent's output directory for one PBMC3k benchmark task.

Usage: python benchmark/evaluation/pbmc3k_benchmark/score.py TASK_ID AGENT_OUTPUT_DIR [--bench-dir DIR] [--out score.json]

Evaluator-only. Definitions are in benchmark/definitions/<task>/task_spec.json;
reference files are in benchmark/reference_data/<task>/. Legacy flat reference
directories are also accepted. Rubrics using report remain blocked until its
original implementation is recovered; existing scores are historical records.
A grader that returns None (optional artifact missing) is excluded and the remaining weights are
renormalized; `weight_scored` reports how much of the rubric could be scored.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from graders import annotation, clustering, markers, normalization, qc, report  # noqa: E402
from graders.common import CANARY, Ctx  # noqa: E402

GRADERS = {"qc": qc.grade, "normalization": normalization.grade, "clustering": clustering.grade,
           "markers": markers.grade, "annotation": annotation.grade, "report": report.grade}


def task_paths(task_id, bench_dir):
    """Resolve modern or legacy benchmark paths without changing task identity."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", task_id):
        raise ValueError("task_id must be a single alphanumeric/underscore/hyphen identifier")
    root = Path(bench_dir)
    definitions = root / "definitions"
    for definition_dir in sorted(definitions.iterdir()) if definitions.is_dir() else ():
        definition = definition_dir / "task_spec.json"
        if not definition.is_file():
            continue
        try:
            spec = json.loads(definition.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        benchmark_file = definition_dir / "benchmark.yaml"
        legacy_id = None
        if benchmark_file.is_file():
            for line in benchmark_file.read_text().splitlines():
                if line.startswith("legacy_task_id:"):
                    legacy_id = line.split(":", 1)[1].strip().strip("\"'")
                    break
        normalized_folder = re.sub(r"^task-\d+-", "", definition_dir.name, flags=re.IGNORECASE)
        normalized_folder = normalized_folder.replace("-", "_")
        stable_id = re.match(r"^(TASK-\d+)-", definition_dir.name, flags=re.IGNORECASE)
        if (definition_dir.name.lower() == task_id.lower()
                or normalized_folder.lower() == task_id.lower()
                or (stable_id and stable_id.group(1).lower() == task_id.lower())
                or (legacy_id and legacy_id.lower() == task_id.lower())
                or spec.get("task_id", "").lower() == task_id.lower()):
            return definition, root / "reference_data" / definition_dir.name
    ref_dir = root / task_id
    if not (ref_dir / "task_spec.json").is_file():
        sys.exit(f"Reference files for {task_id} not found at {ref_dir}. Pass --bench-dir or set PBMC_REF_DIR "
                 "to the benchmark root (see benchmark/README.md).")
    return ref_dir / "task_spec.json", ref_dir


def score_task(task_id, agent_dir, bench_dir):
    definition, ref_dir = task_paths(task_id, bench_dir)
    spec = json.loads(definition.read_text())
    ctx = Ctx(agent_dir, ref_dir)
    sections, details, weights = {}, {}, {}
    for g in spec["graders"]:
        score, info = GRADERS[g["name"]](ctx, g["params"])
        sections[g["name"]], details[g["name"]], weights[g["name"]] = score, info, g["weight"]
    scored = {k: v for k, v in sections.items() if v is not None}
    total = sum(weights.values())
    used = sum(weights[k] for k in scored)
    overall = sum(weights[k] * v for k, v in scored.items()) / used if used else 0.0
    return {"task_id": task_id, "overall": overall, "weight_scored": round(used / total, 3),
            "sections": sections, "weights": weights, "details": details, "canary": CANARY}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task_id")
    ap.add_argument("agent_dir")
    ap.add_argument("--bench-dir", default=os.environ.get("PBMC_REF_DIR") or
                    str(Path(__file__).resolve().parents[2]),
                    help="benchmark root containing definitions/ and reference_data/ "
                         "(default: $PBMC_REF_DIR, else this environment's benchmark/)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    res = score_task(a.task_id, a.agent_dir, a.bench_dir)
    print(f"\n=== {res['task_id']}: {a.agent_dir} ===")
    for k, v in res["sections"].items():
        print(f"  {k:<14} {'not scored' if v is None else f'{v:.3f}'}   (weight {res['weights'][k]})")
    print(f"  {'OVERALL':<14} {res['overall']:.3f}   (weight scored {res['weight_scored']})\n")
    print(json.dumps(res["details"], indent=2, default=str))
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=2, default=str))


if __name__ == "__main__":
    main()
