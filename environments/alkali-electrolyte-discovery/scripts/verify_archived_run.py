"""Check the checked-in reference run and embedded evidence without replaying it."""

import csv
import json
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def main():
    environment = Path(__file__).resolve().parents[1]
    run_path = environment / "runs/TASK-001/RUN-20261214-001/run.json"
    run = load(run_path)
    result = (run_path.parent / run["result_path"]).resolve()
    provenance = load(result / "provenance.json")
    manifest_path = run_path.parent / run["input_manifest"]
    manifest = load(manifest_path)
    for field in ("task_id", "run_id"):
        check(run[field] == provenance[field] == manifest[field], field)

    config = run_path.parent / run["config_path"]
    check(sha256(config.read_bytes()) == run["reconstructed_task_config_sha256"]
          == provenance["reconstructed_task_config_sha256"], "repository configuration hash")

    artifacts = {}
    for entry in provenance["artifacts"]:
        name = entry["original_filename"]
        check(name not in artifacts, f"duplicate original filename {name}")
        path = result / entry["path"]
        timestamp = datetime.fromtimestamp(entry["original_mtime_unix_ns"] // 1_000_000_000, timezone.utc)
        check(entry["timestamp_utc"] == timestamp.strftime("%Y%m%dT%H%M%SZ"), f"filename timestamp {name}")
        components = ("artifact_id", "tool", "timestamp_utc", "run_reference", "model_identifier", "filename_parameters")
        expected = "_".join(entry[field] for field in components) + Path(name).suffix.lower()
        check(path.name == entry["stored_filename"] == expected, f"stored filename {name}")
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact ID {name}")
        check(entry["run_reference"].upper() == run["run_id"], f"filename run reference {name}")
        artifacts[name] = path
        data = (result / entry["path"]).read_bytes()
        check(len(data) == entry["bytes"] and sha256(data) == entry["sha256"], entry["path"])

    check(len(set(artifacts.values())) == len(artifacts), "unique stored artifact paths")

    # Evaluation record checks
    eval_path = result / provenance["evaluation"]
    eval_bytes = eval_path.read_bytes()
    check(len(eval_bytes) == provenance["evaluation_bytes"]
          and sha256(eval_bytes) == provenance["evaluation_sha256"], "evaluation record hash")
    evaluation = json.loads(eval_bytes)
    check(evaluation["evaluation_status"] == "completed", "evaluation status")
    for field in ("task_id", "run_id"):
        check(evaluation[field] == run[field] == provenance[field], f"evaluation {field}")
    for stage in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
        check(stage in evaluation, f"evaluation stage {stage}")
        cls_val = evaluation[stage]["classification"]
        reg_val = evaluation[stage]["regression"]
        check(cls_val in {0, 1} and not isinstance(cls_val, bool), f"evaluation classification {stage}")
        check(isinstance(reg_val, (int, float)) and not isinstance(reg_val, bool) and 0.0 <= reg_val <= 10.0,
              f"evaluation regression {stage}")

    # Screen counts check (byte-matched screen_counts.json)
    sc = load(artifacts["screen_counts.json"])
    check(sc["combined"]["passed_all_awaiting_validation"] == 1695, "combined pass count")
    check(sc["combined"]["failed_primary"] == 131515, "combined fail count")
    check(sc["combined"]["unevaluated_missing_data"] == 947633, "combined unevaluated count")
    check(sc["combined"]["passed_all_awaiting_validation"] + sc["combined"]["failed_primary"] + sc["combined"]["unevaluated_missing_data"] == 1080843, "screen counts sum")

    # Candidate comparison sanity (5 rows in file, 1,695 total passers, 11 QC-validated)
    with artifacts["candidate_comparison.csv"].open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    check(len(rows) == 5, "candidate_comparison row count")
    check(all(r["high_acc_validation_method"] for r in rows), "candidate_comparison methods")
    for r in rows:
        check(r["high_acc_status"] == "completed", f"candidate {r['molecule_id']} validation status")
        check(r["validated_dHf_sign"] == "negative", f"candidate {r['molecule_id']} validated dHf sign")

    # Extended QC sanity (6 rows, all negative)
    with artifacts["extended_qc_validation_results.csv"].open(newline="", encoding="utf-8") as f:
        ext_rows = list(csv.DictReader(f))
    check(len(ext_rows) == 6, "extended QC row count")
    for r in ext_rows:
        check(r["status"] == "completed", f"extended {r['molecule_id']} status")
        check(float(r["dhf_298_kcal_mol"]) < 0, f"extended {r['molecule_id']} dhf negative")

    # Original QC sanity (5 rows, all negative)
    with artifacts["G4MP2_validation_results.csv"].open(newline="", encoding="utf-8") as f:
        g4_rows = list(csv.DictReader(f))
    check(len(g4_rows) == 5, "original QC row count")
    for r in g4_rows:
        check(r["status"] == "completed", f"original {r['molecule_id']} status")
        check(r["dhf_sign"] == "negative", f"original {r['molecule_id']} dhf sign")

    print(f"PASS: {len(artifacts)} normalized artifact filenames")
    print(f"PASS: {len(sc['combined'])} screening-count fields; 1,080,843 total structural valid")
    print(f"PASS: 1,695 passed / 131,515 failed / 947,633 unevaluated")
    print(f"PASS: 5 original + 6 extended QC validations (11 total), all negative ΔHf")
    print(f"PASS: evaluation record shape valid (task {evaluation['task_id']})")


if __name__ == "__main__":
    main()
