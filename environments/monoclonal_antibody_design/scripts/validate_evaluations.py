#!/usr/bin/env python3
"""Validate all four-stage evaluation records, reports, and package parity.

Checks performed (read-only):
1. Mandatory JSON Schema validation (Draft 2020-12 via `jsonschema`) against
   config/schemas/evaluation.schema.json, plus strict semantic checks
   (no booleans as ints, exact task_id/run_id match, and evaluation_status
   consistency with null values in partial/not_evaluated records).
2. 1:1 (task_id, run_id) parity across runs/, config/tasks/, and results/.
3. Every result directory contains REPORT.md, provenance.json, evaluation.json,
   and evaluation_report.md.
4. Every evaluation_report.md records evaluation method (AI, SME, or AI_SME)
   and evaluator identity, includes non-empty score justifications and evidence
   references for all four stages, matches the scores in evaluation.json
   (including null values for partial/not_evaluated stages), contains no local
   absolute paths, and every relative Markdown evidence link resolves to an
   existing repository file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import jsonschema  # type: ignore
except ImportError as exc:  # pragma: no cover - mandatory dependency check
    raise SystemExit(
        "ERROR: 'jsonschema' is required for mandatory JSON Schema validation. "
        "Install it with: pip install jsonschema"
    ) from exc

ENV_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ENV_ROOT / "config" / "schemas" / "evaluation.schema.json"

REQUIRED_TOP_KEYS = {
    "task_id",
    "run_id",
    "evaluation_status",
    "hypothesis_generation",
    "workflow_planning",
    "workflow_execution",
    "outcome",
}
STAGES = [
    "hypothesis_generation",
    "workflow_planning",
    "workflow_execution",
    "outcome",
]
STAGE_HEADINGS = [
    "## 1. Hypothesis generation",
    "## 2. Workflow planning",
    "## 3. Workflow execution",
    "## 4. Outcome",
]
ALLOWED_EVAL_METHODS = {"AI", "SME", "AI_SME"}
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
METHOD_RE = re.compile(r"\*\*Evaluation method:\*\*\s*`([^`]+)`")
EVALUATOR_RE = re.compile(r"\*\*Evaluator:\*\*\s*`([^`]+)`")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def format_stage_score_snippet(classification: int | None, regression: int | float | None) -> str:
    cls_str = "null" if classification is None else str(classification)
    reg_str = "null" if regression is None else f"{float(regression):.1f}/10"
    return f"`classification: {cls_str}`, `regression: {reg_str}`"


def load_schema_validator(schema_path: Path) -> jsonschema.Draft202012Validator:
    if not schema_path.is_file():
        raise FileNotFoundError(f"Mandatory schema file not found: {schema_path}")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema)


def validate_record_schema(
    data: object,
    task_id: str,
    run_id: str,
    rel: str,
    js_validator: jsonschema.Draft202012Validator,
) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel}: root JSON value must be an object"]

    # Mandatory JSON Schema validation
    for err in js_validator.iter_errors(data):
        path_str = ".".join(str(p) for p in err.path) or "<root>"
        errors.append(f"{rel} [jsonschema @ {path_str}]: {err.message}")

    # Strict semantic checks beyond JSON Schema
    if set(data.keys()) != REQUIRED_TOP_KEYS:
        extra = sorted(set(data.keys()) - REQUIRED_TOP_KEYS)
        missing = sorted(REQUIRED_TOP_KEYS - set(data.keys()))
        errors.append(f"{rel}: key mismatch (missing={missing}, extra={extra})")
        return errors

    if data["task_id"] != task_id:
        errors.append(f"{rel}: task_id {data['task_id']!r} != directory {task_id!r}")
    if data["run_id"] != run_id:
        errors.append(f"{rel}: run_id {data['run_id']!r} != directory {run_id!r}")

    status = data["evaluation_status"]
    if status not in {"completed", "partial", "not_evaluated"}:
        errors.append(f"{rel}: invalid evaluation_status {status!r}")

    null_count = 0
    total_fields = 0
    for stage in STAGES:
        obj = data[stage]
        if not isinstance(obj, dict) or set(obj.keys()) != {"classification", "regression"}:
            errors.append(f"{rel}: stage {stage} must contain only classification and regression")
            continue
        cls_val = obj["classification"]
        reg_val = obj["regression"]
        total_fields += 2
        if cls_val is None:
            null_count += 1
        elif type(cls_val) is not int or cls_val not in (0, 1):
            errors.append(f"{rel}: {stage}.classification must be integer 0, 1, or null (got {cls_val!r})")
        if reg_val is None:
            null_count += 1
        elif type(reg_val) not in (int, float) or not (0.0 <= float(reg_val) <= 10.0):
            errors.append(f"{rel}: {stage}.regression must be numeric in [0, 10] or null (got {reg_val!r})")

    if null_count == 0 and status != "completed":
        errors.append(f"{rel}: no null stage values but evaluation_status is {status!r}")
    elif 0 < null_count < total_fields and status != "partial":
        errors.append(f"{rel}: {null_count} null stage values but evaluation_status is {status!r}")
    elif null_count == total_fields and status != "not_evaluated":
        errors.append(f"{rel}: all stage values null but evaluation_status is {status!r}")

    return errors


def validate_report_file(
    rep_path: Path,
    res_dir: Path,
    rel_dir: str,
    eval_data: dict | None,
) -> tuple[list[str], int]:
    errors: list[str] = []
    link_count = 0
    text = rep_path.read_text(encoding="utf-8")

    if "/home/" in text or "file://" in text:
        errors.append(f"{rel_dir}/evaluation_report.md: contains local absolute path")

    # Verify evaluation method and evaluator attribution
    method_match = METHOD_RE.search(text)
    if not method_match or method_match.group(1) not in ALLOWED_EVAL_METHODS:
        errors.append(
            f"{rel_dir}/evaluation_report.md: missing or invalid Evaluation method "
            f"(expected one of {sorted(ALLOWED_EVAL_METHODS)})"
        )
    eval_match = EVALUATOR_RE.search(text)
    if not eval_match or not eval_match.group(1).strip():
        errors.append(f"{rel_dir}/evaluation_report.md: missing Evaluator identity")

    # Verify all 4 stage headings and non-empty per-stage justifications
    positions: list[tuple[str, int]] = []
    for heading in STAGE_HEADINGS:
        idx = text.find(heading)
        if idx == -1:
            errors.append(f"{rel_dir}/evaluation_report.md: missing heading {heading!r}")
        else:
            positions.append((heading, idx))

    if len(positions) == len(STAGE_HEADINGS):
        for i, (heading, pos) in enumerate(positions):
            end = positions[i + 1][1] if i + 1 < len(positions) else len(text)
            section = text[pos:end]
            j_match = re.search(r"\*\*Score justification:\*\*\s*(.+)", section)
            if not j_match or not j_match.group(1).strip():
                errors.append(f"{rel_dir}/evaluation_report.md: missing score justification under {heading!r}")
            if "**Evidence & limitations:**" not in section:
                errors.append(f"{rel_dir}/evaluation_report.md: missing Evidence & limitations under {heading!r}")

    # Verify score parity with evaluation.json (safely handling null values)
    if eval_data is not None and all(
        isinstance(eval_data.get(stage), dict)
        and "classification" in eval_data[stage]
        and "regression" in eval_data[stage]
        for stage in STAGES
    ):
        for stage in STAGES:
            c = eval_data[stage]["classification"]
            r = eval_data[stage]["regression"]
            # Guard against invalid types already reported by schema validation
            if c is not None and type(c) is not int:
                continue
            if r is not None and type(r) not in (int, float):
                continue
            expected_snippet = format_stage_score_snippet(c, r)
            if expected_snippet not in text:
                errors.append(
                    f"{rel_dir}/evaluation_report.md: score mismatch for {stage} "
                    f"(expected {expected_snippet})"
                )

    # Verify all relative links resolve to existing repository files
    found_links = 0
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip("<>").split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        found_links += 1
        link_count += 1
        resolved = (res_dir / target).resolve()
        if not resolved.is_file():
            errors.append(f"{rel_dir}/evaluation_report.md: broken evidence link {raw_target!r}")
    if found_links == 0:
        errors.append(f"{rel_dir}/evaluation_report.md: no relative evidence links found")

    return errors, link_count


def validate_environment(env_root: Path = ENV_ROOT) -> dict:
    errors: list[str] = []
    schema_path = env_root / "config" / "schemas" / "evaluation.schema.json"
    js_validator = load_schema_validator(schema_path)

    runs_set = {
        (p.parent.name, p.name)
        for p in (env_root / "runs").glob("TASK-*/*")
        if p.is_dir()
    }
    config_set = {
        (p.parent.name, p.stem)
        for p in (env_root / "config" / "tasks").glob("TASK-*/*.json")
        if p.is_file()
    }
    results_set = {
        (p.parent.name, p.name)
        for p in (env_root / "results").glob("TASK-*/*")
        if p.is_dir()
    }

    if runs_set != config_set:
        errors.append(
            f"runs/ vs config/tasks/ mismatch: only_in_runs={sorted(runs_set - config_set)}, "
            f"only_in_config={sorted(config_set - runs_set)}"
        )
    if runs_set != results_set:
        errors.append(
            f"runs/ vs results/ mismatch: only_in_runs={sorted(runs_set - results_set)}, "
            f"only_in_results={sorted(results_set - runs_set)}"
        )

    eval_count = 0
    report_count = 0
    link_count = 0
    exec_statuses: dict[str, int] = {}
    eval_statuses: dict[str, int] = {}

    for task_id, run_id in sorted(runs_set):
        res_dir = env_root / "results" / task_id / run_id
        rel_dir = f"results/{task_id}/{run_id}"

        for req_name in ("REPORT.md", "provenance.json", "evaluation.json", "evaluation_report.md"):
            if not (res_dir / req_name).is_file():
                errors.append(f"{rel_dir}: missing required file {req_name}")

        # Validate provenance.json
        prov_path = res_dir / "provenance.json"
        if prov_path.is_file():
            try:
                prov = json.loads(prov_path.read_text(encoding="utf-8"))
                ex_st = str(prov.get("execution_status", "unknown"))
                exec_statuses[ex_st] = exec_statuses.get(ex_st, 0) + 1
                if prov.get("task_id") != task_id or prov.get("run_id") != run_id:
                    errors.append(f"{rel_dir}/provenance.json: task_id/run_id mismatch")
            except Exception as exc:
                errors.append(f"{rel_dir}/provenance.json: invalid JSON ({exc})")

        # Validate evaluation.json
        eval_path = res_dir / "evaluation.json"
        eval_data = None
        if eval_path.is_file():
            try:
                eval_data = json.loads(eval_path.read_text(encoding="utf-8"))
                eval_count += 1
                st = str(eval_data.get("evaluation_status", "unknown")) if isinstance(eval_data, dict) else "invalid"
                eval_statuses[st] = eval_statuses.get(st, 0) + 1
                errors.extend(
                    validate_record_schema(
                        eval_data, task_id, run_id, f"{rel_dir}/evaluation.json", js_validator
                    )
                )
            except Exception as exc:
                errors.append(f"{rel_dir}/evaluation.json: invalid JSON ({exc})")

        # Validate evaluation_report.md
        rep_path = res_dir / "evaluation_report.md"
        if rep_path.is_file():
            report_count += 1
            rep_errors, rep_links = validate_report_file(
                rep_path, res_dir, rel_dir, eval_data if isinstance(eval_data, dict) else None
            )
            errors.extend(rep_errors)
            link_count += rep_links

    # Verify SHA-256 checksums for TASK-004/run_005 newly completed package
    r5_prov_path = (
        env_root
        / "results"
        / "TASK-004"
        / "run_005_epitope_abgen_antibmpnn_legacy_142cec7d6ee6"
        / "provenance.json"
    )
    if r5_prov_path.is_file():
        r5_prov = json.loads(r5_prov_path.read_text(encoding="utf-8"))
        for art in r5_prov.get("artifacts", []):
            art_file = r5_prov_path.parent / art["path"]
            if not art_file.is_file():
                errors.append(f"TASK-004/run_005 provenance artifact missing: {art['path']}")
            elif sha256_file(art_file) != art["sha256"]:
                errors.append(f"TASK-004/run_005 provenance sha256 mismatch: {art['path']}")

    return {
        "runs": len(runs_set),
        "configs": len(config_set),
        "results": len(results_set),
        "evaluations_validated": eval_count,
        "reports_validated": report_count,
        "evidence_links_verified": link_count,
        "evaluation_status_counts": eval_statuses,
        "execution_status_counts": exec_statuses,
        "jsonschema_mandatory": True,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate monoclonal antibody design evaluations.")
    parser.add_argument(
        "--env-root",
        type=Path,
        default=ENV_ROOT,
        help="Path to environments/monoclonal_antibody_design",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON summary.")
    args = parser.parse_args()

    summary = validate_environment(args.env_root)
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(
            f"Runs: {summary['runs']} | Configs: {summary['configs']} | Results: {summary['results']}"
        )
        print(
            f"Evaluations validated: {summary['evaluations_validated']} | "
            f"Reports validated: {summary['reports_validated']} | "
            f"Evidence links verified: {summary['evidence_links_verified']}"
        )
        print(f"evaluation_status counts: {summary['evaluation_status_counts']}")
        print(f"underlying execution_status counts: {summary['execution_status_counts']}")
        print(f"jsonschema mandatory validation: {summary['jsonschema_mandatory']}")
        if summary["errors"]:
            print(f"ERRORS ({len(summary['errors'])}):")
            for err in summary["errors"][:50]:
                print(f"  - {err}")
        else:
            print("PASS: 0 errors.")

    return 0 if not summary["errors"] else 1


if __name__ == "__main__":
    sys.exit(main())
