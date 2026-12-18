"""Check the checked-in reference run and embedded evidence without replaying it."""

import json
import hashlib
import re
import sys
from pathlib import Path

def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")

def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()

def main():
    environment = Path(__file__).resolve().parents[1]
    run_path = environment / "runs/TASK-001/RUN-001/run.json"
    run = json.loads(run_path.read_bytes())
    result = (run_path.parent / run["result_path"]).resolve()
    provenance = json.loads((result / "provenance.json").read_bytes())
    manifest = json.loads((run_path.parent / run["input_manifest"]).read_bytes())

    for field in ("task_id", "run_id"):
        check(run[field] == provenance[field] == manifest[field], field)

    config_path = (run_path.parent / run["config_path"]).resolve()
    config_bytes = config_path.read_bytes()
    check(sha256_hex(config_bytes) == run["reconstructed_task_config_sha256"], "repository configuration hash")

    artifacts = {}
    for entry in provenance["artifacts"]:
        name = entry["original_filename"]
        check(name not in artifacts, f"duplicate original filename {name}")
        path = result / entry["path"]
        data = path.read_bytes()
        check(len(data) == entry["bytes"] and sha256_hex(data) == entry["sha256"], entry["path"])
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact ID {name}")
        check(entry["run_reference"].upper() == run["run_id"], f"filename run reference {name}")
        artifacts[name] = path

    check(len(set(artifacts.values())) == len(artifacts), "unique stored artifact paths")

    evaluation = json.loads((result / "evaluation.json").read_bytes())
    check(evaluation["evaluation_status"] == "completed", "evaluation status")
    check(evaluation["task_id"] == "TASK-001", "evaluation task id")
    check(evaluation["run_id"] == "RUN-001", "evaluation run id")
    for stage in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
        check(stage in evaluation, f"evaluation stage {stage}")
        check(evaluation[stage]["classification"] in {0, 1}, f"evaluation classification {stage}")
        check(0.0 <= evaluation[stage]["regression"] <= 10.0, f"evaluation regression {stage}")

    check((result / "REPORT.md").exists(), "REPORT.md missing")

    print(f"PASS: {len(artifacts)} normalized artifact filenames")
    print(f"PASS: evaluation record shape valid (task {evaluation['task_id']}, run {evaluation['run_id']})")
    print(f"PASS: provenance.json verified ({len(provenance['artifacts'])} artifacts)")
    print(f"PASS: repository configuration hash verified")

if __name__ == "__main__":
    main()
