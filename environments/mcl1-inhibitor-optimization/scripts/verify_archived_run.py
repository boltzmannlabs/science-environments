"""Check the checked-in reference run and embedded evidence without replaying it."""

import hashlib
import json
from datetime import datetime
from pathlib import Path


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def main():
    environment = Path(__file__).resolve().parents[1]
    run_path = environment / "runs/TASK-001/RUN-001/run.json"
    run = load(run_path)
    result = (run_path.parent / run["result_path"]).resolve()
    provenance = load(result / "provenance.json")
    manifest = load(run_path.parent / run["input_manifest"])

    # Task and run identity must agree across run record, provenance, input manifest and evaluation.
    for field in ("task_id", "run_id"):
        check(run[field] == provenance[field] == manifest[field], f"{field} identity")

    # Reconstructed configuration: hash and labeling. The hash is of the checked-in
    # reconstructed configuration only; it must never be presented as an original
    # resolved runtime configuration hash.
    config_path = (run_path.parent / run["config_path"]).resolve()
    config_bytes = config_path.read_bytes()
    check(sha256_hex(config_bytes) == run["reconstructed_task_config_sha256"],
          "reconstructed repository configuration hash")
    config = load(config_path)
    check(config["task_id"] == run["task_id"], "configuration task id")
    check(config["configuration_kind"] == "reconstructed_from_report_and_prompt",
          "configuration must be labeled reconstructed, not an original runtime configuration")
    check(config["configuration_evidence"]["original_resolved_runtime_configuration"] == "unavailable",
          "original resolved runtime configuration must be marked unavailable")

    # Unavailable historical execution metadata must be classified with an explicit
    # status and reason, not merely left blank.
    for field in ("started_at", "completed_at", "code_commit", "resolved_config_sha256"):
        check(run.get(field) is None, f"unavailable run metadata {field} must be null")
        meta = run["historical_execution_metadata"].get(field)
        check(isinstance(meta, dict) and meta.get("status") == "unavailable",
              f"historical metadata status {field}")
        check(isinstance(meta, dict) and bool(meta.get("reason")),
              f"historical metadata reason {field}")

    # Artifacts: repository-wide 6-component CONTRIBUTING.md filename format,
    # identity fields, hashes and bytes.
    artifacts = {}
    components = ("artifact_id", "tool", "timestamp_utc", "run_reference", "model_identifier", "filename_parameters")
    for entry in provenance["artifacts"]:
        name = entry["original_filename"]
        check(name not in artifacts, f"duplicate original filename {name}")
        try:
            datetime.strptime(entry["timestamp_utc"], "%Y%m%dT%H%M%SZ")
        except (ValueError, TypeError):
            raise SystemExit(f"FAIL: artifact timestamp format {name}")
        for field in components:
            val = entry.get(field)
            check(isinstance(val, str) and bool(val) and "_" not in val,
                  f"artifact component {field} invalid for {name}")
        ext = Path(name).suffix.lower()
        expected_name = "_".join(entry[field] for field in components) + ext
        path = result / entry["path"]
        check(len(path.stem.split("_")) == 6, f"artifact filename component count {name}")
        check(path.name == entry.get("stored_filename") == expected_name, f"stored filename {name}")
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact ID {name}")
        check(entry["run_reference"] == run["run_id"].lower(), f"filename run reference {name}")
        check(entry["filename_parameters"] == Path(name).stem.lower().replace("_", "-"),
              f"filename parameters mapping {name}")
        try:
            data = path.read_bytes()
        except FileNotFoundError:
            raise SystemExit(f"FAIL: missing artifact file {entry['path']}")
        check(len(data) == entry["bytes"] and sha256_hex(data) == entry["sha256"], entry["path"])
        artifacts[name] = path

    check(len(set(artifacts.values())) == len(artifacts), "unique stored artifact paths")

    # Provenance reference naming: the benchmark review must not be presented as the
    # structured evaluation record.
    check("benchmark_review" in provenance, "provenance benchmark_review field")
    check("evaluation_record" not in provenance, "provenance must not use evaluation_record")
    check(provenance["evaluation"] == "evaluation.json", "provenance evaluation reference")

    # Evaluation record checks.
    evaluation = load(result / "evaluation.json")
    check(evaluation["evaluation_status"] == "completed", "evaluation status")
    check(evaluation["task_id"] == run["task_id"], "evaluation task id")
    check(evaluation["run_id"] == run["run_id"], "evaluation run id")
    for stage in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
        check(stage in evaluation, f"evaluation stage {stage}")
        check(evaluation[stage]["classification"] in (0, 1), f"evaluation classification {stage}")
        check(0.0 <= evaluation[stage]["regression"] <= 10.0, f"evaluation regression {stage}")

    # Report must be present.
    try:
        report_ok = (result / provenance["report"]).exists()
    except FileNotFoundError:
        report_ok = False
    check(report_ok, "report missing")

    print(f"PASS: {len(artifacts)} normalized artifact filenames and hashes")
    print("PASS: task/run identity consistent across run record, provenance, manifest, evaluation")
    print("PASS: reconstructed configuration hash and labeling verified")
    print("PASS: unavailable historical execution metadata classified with reasons")
    print(f"PASS: evaluation record valid (task {evaluation['task_id']}, run {evaluation['run_id']})")


if __name__ == "__main__":
    main()
