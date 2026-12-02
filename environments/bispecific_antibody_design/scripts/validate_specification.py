#!/usr/bin/env python3
"""Validate the bispecific specification offline; no molecular execution is performed."""

import argparse
import csv
from collections import Counter
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


TASKS = {
    "TASK-001": ("tnf-il23-tandem-vhh-design", 9),
    "TASK-002": ("tnf-il6r-tandem-scfv-optimization", 2),
    "TASK-003": ("egfr-met-arm-optimization", 7),
    "TASK-004": ("egfr-il12-il23-chain-pairing", 4),
    "TASK-005": ("fc-heterodimer-design", 4),
}
TASK_SECTIONS = (
    "Metadata", "Description", "Target", "Design Constraints",
    "Evaluation Metrics", "Expected Output", "Important Instructions",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root):
    root = root.resolve()
    files = sorted(p for p in root.rglob("*") if p.is_file())
    require(files, f"No specification files found at {root}")
    names = [str(p.relative_to(root)) for p in files]
    require(len(names) == len({n.casefold() for n in names}), "Case-colliding paths")
    for path in files:
        require(not path.is_symlink(), f"Unexpected symlink: {path}")
        require(
            all(not re.search(r'[<>:"/\\|?*\s]', part) for part in path.relative_to(root).parts),
            f"Nonportable path: {path}",
        )

    markdown = {p: p.read_text(encoding="utf-8") for p in files if p.suffix == ".md"}
    links = 0
    for path, text in markdown.items():
        require("\ufffd" not in text and "\x00" not in text, f"Invalid text: {path}")
        require(not re.search(r"monoclonal", text, re.I), f"Unrelated terminology: {path}")
        require("**Benchmark ID:**" not in text, f"Separate benchmark identifier: {path}")
        require(len(re.findall(r"^```", text, re.M)) % 2 == 0, f"Unclosed code fence: {path}")
        if path != root / "tasks/README.md":
            require(not re.search(r"task_\d{3}_", text), f"Legacy task ID outside migration map: {path}")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = target.strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or target.startswith("#"):
                continue
            require((path.parent / unquote(parsed.path)).resolve().exists(), f"Broken link: {path}: {target}")
            links += 1

    expected_dirs = {f"{task_id}-{slug}" for task_id, (slug, _) in TASKS.items()}
    actual_dirs = {p.name for p in (root / "tasks").iterdir() if p.is_dir()}
    require(actual_dirs == expected_dirs, "Task folders must use the full numbered task names")
    expected_benchmarks = expected_dirs
    actual_benchmarks = {p.name for p in (root / "benchmark/definitions").iterdir() if p.is_dir()}
    require(actual_benchmarks == expected_benchmarks, "Benchmark folders must match the full task folder names")
    references = {}
    for task_id, (slug, _) in TASKS.items():
        task_name = f"{task_id}-{slug}"
        task = (root / "tasks" / task_name / "task.md").read_text()
        require(task.startswith(f"# {task_id} — "), f"Task title mismatch: {task_id}")
        require(re.findall(r"^## (.+)$", task, re.M) == list(TASK_SECTIONS), f"Task sections: {task_id}")
        for field in (f"- Task ID: {task_id}", "- Environment: bispecific_antibody_design", "- Status: planned"):
            require(field in task.split("## Description", 1)[0], f"Missing task metadata: {task_id}: {field}")
        require(f"results/{task_name}/<RUN-ID>/" in task, f"Result task name mismatch: {task_id}")
        reference = (root / "benchmark/definitions" / task_name / "reference.md").read_text()
        require(f"**Task ID:** `{task_id}`" in reference, f"Benchmark task mismatch: {slug}")
        require(re.findall(r"^## (.+)$", reference, re.M) == ["Published Results", "Evaluation Criteria"], f"Benchmark sections: {slug}")
        require(f"../../../tasks/{task_name}/task.md" in reference, f"Benchmark task link mismatch: {task_name}")
        require(f"../../benchmark/definitions/{task_name}/reference.md" in task, f"Task benchmark link mismatch: {task_id}")
        references[task_id] = reference

    migration = markdown[root / "tasks/README.md"]
    recorded = set(re.findall(r"\| `(task_\d{3}_\w+)` \| `(TASK-\d{3})` \|", migration))
    expected = {
        (f"task_{task_id[-3:]}_{slug.replace('-', '_')}", task_id)
        for task_id, (slug, _) in TASKS.items()
    }
    require(recorded == expected, "Incomplete or incorrect task ID migration map")
    for name in ("README.md", "ENVIRONMENT_SPEC.md", "benchmark/README.md", "benchmark/definitions/README.md"):
        require("<task-name>/reference.md" in markdown[root / name], f"Missing task-name benchmark layout: {name}")
    for name in ("README.md", "ENVIRONMENT_SPEC.md"):
        require("evaluation/<task-name>/<RUN-ID>/" in markdown[root / name], f"Missing task-name evaluation layout: {name}")

    for name in ("README.md", "ENVIRONMENT_SPEC.md", "config/README.md"):
        require("config/tasks/<task-name>/<RUN-ID>.json" in markdown[root / name], f"Missing task/run configuration contract: {name}")
    for name in ("ENVIRONMENT_SPEC.md", "config/README.md"):
        require("runs/<task-name>/<RUN-ID>/resolved_config.json" in markdown[root / name], f"Missing resolved run configuration contract: {name}")
    require("filename matches the run ID in its metadata" in markdown[root / "config/README.md"], "Configuration filename/run identity contract missing")
    require("config/tasks/<task-name>.json" not in "\n".join(markdown.values()), "Flat task configuration path remains")
    require("<TASK-ID>" not in "\n".join(markdown.values()), "ID-based path placeholder remains")
    config_dir = root / "config/tasks"
    task_ids_by_name = {f"{task_id}-{slug}": task_id for task_id, (slug, _) in TASKS.items()}
    if config_dir.exists():
        for task_dir in config_dir.iterdir():
            require(task_dir.is_dir() and task_dir.name in task_ids_by_name, f"Invalid configuration task folder: {task_dir}")
            for path in task_dir.iterdir():
                require(path.is_file() and path.suffix == ".json", f"Invalid run configuration location: {path}")
                config = json.loads(path.read_text())
                require(config.get("task_id") == task_ids_by_name[task_dir.name], f"Configuration task ID mismatch: {path}")
                require(config.get("run_id") == path.stem, f"Configuration run ID mismatch: {path}")
                require(bool(config.get("config_id")) and bool(config.get("config_version")), f"Missing configuration identity/version: {path}")

    csv_path = root / "benchmark/reference_data/published_metrics.csv"
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames
        rows = list(reader)
    required_fields = [
        "task_id", "record_id", "metric", "value", "unit", "evidence_type", "scope",
        "method", "source_url", "source_location", "denominator", "approximate",
    ]
    require(fields == required_fields, "Published-reference CSV schema mismatch")
    require(len(rows) == 26, "Expected 26 published-reference records")
    for row in rows:
        require(set(row) == set(required_fields) and all(isinstance(v, str) for v in row.values()), "Malformed CSV row")
    require(len({(r["task_id"], r["record_id"]) for r in rows}) == len(rows), "Duplicate reference records")
    require(Counter(r["task_id"] for r in rows) == {task_id: n for task_id, (_, n) in TASKS.items()}, "Reference counts or task IDs differ")
    require(len({r["source_url"] for r in rows}) == 5, "Expected five source DOIs")
    evidence = Counter(r["evidence_type"] for r in rows)
    require(evidence == {"computed": 19, "computed_vs_experimental": 3, "model_vs_experimental_structure": 4}, "Reference evidence-type counts differ")
    require(sum(r["approximate"] == "true" for r in rows) == 1, "Approximate-value flags differ")
    for row in rows:
        require(set(row) == set(required_fields), "Malformed CSV row")
        require(all(row[k] and row[k].strip() for k in required_fields if k != "denominator"), f"Missing reference field: {row['record_id']}")
        require(row["approximate"] in {"true", "false"}, "Invalid approximate flag")
        value = Decimal(row["value"])
        require(value.is_finite(), f"Nonfinite reference value: {row['record_id']}")
        require(row["source_url"].startswith("https://doi.org/"), "Reference requires a DOI URL")
        reference = references[row["task_id"]]
        require(row["source_url"] in reference, f"Reference DOI mismatch: {row['record_id']}")
        numbers = {Decimal(n) for n in re.findall(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?", reference.replace("−", "-"))}
        require(value in numbers, f"Reference value absent from benchmark: {row['record_id']}")
        if row["denominator"]:
            require(Decimal(row["denominator"]) in numbers, f"Reference denominator mismatch: {row['record_id']}")

    fc = references["TASK-005"]
    for design, pdb in (("7.8", "5DJZ"), ("11.2", "5DJ0"), ("20.8", "5DJY"), ("20.8.34", "5DK0")):
        require(f"| {design} | [{pdb}](https://www.rcsb.org/structure/{pdb}) |" in fc, f"Missing Fc structure mapping: {design}")
    require("not the complete aggregate benchmark panel" in fc and "nine structures" in fc, "Fc example and aggregate populations are not distinguished")
    status = markdown[root / "STATUS.md"]
    require("**Current maturity: Specification.**" in status, "Maturity must remain Specification")
    require("no recorded scientific executions" in status, "Scientific execution status missing")
    return len(markdown), links, len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="Environment directory; defaults to this script's environment")
    args = parser.parse_args()
    try:
        markdown, links, rows = validate(args.root)
    except (ValueError, OSError, InvalidOperation, csv.Error) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS: 5 task/benchmark pairs; task metadata, migration map and naming")
    print("PASS: task-name/run-ID configuration layout and run-specific resolved settings")
    print(f"PASS: {markdown} Markdown files; {links} resolving relative links; portable paths")
    print(f"PASS: {rows} published-reference records from 5 DOIs; values, fields and evidence labels")
    print("PASS: Task 005 structure mappings and example/aggregate population distinction")
    print("Scope: offline documentation integrity; no scientific execution or numerical reproduction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
