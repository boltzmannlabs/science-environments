#!/usr/bin/env python3
"""Read-only integrity, schema, and CONTRIBUTING.md naming verifier for TASK-007 / RUN-001."""

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

ENV = Path(__file__).resolve().parents[1]
TASK_ID = "TASK-007"
RUN_ID = "RUN-001"
COMPONENTS = ("artifact_id", "tool", "timestamp_utc", "run_reference", "model_identifier", "filename_parameters")


def check(cond, msg):
    if not cond:
        raise SystemExit(f"FAIL: {msg}")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(path: Path):
    return json.loads(path.read_bytes())


def main():
    run_path = ENV / f"runs/{TASK_ID}/{RUN_ID}/run.json"
    res_dir = ENV / f"results/{TASK_ID}/{RUN_ID}"
    prov_path = res_dir / "provenance.json"
    man_path = ENV / f"runs/{TASK_ID}/{RUN_ID}/input/manifest.json"
    eval_path = res_dir / "evaluation.json"
    cfg_path = ENV / f"config/tasks/{TASK_ID}.json"
    rep_path = res_dir / "REPORT.md"

    run = load(run_path)
    prov = load(prov_path)
    man = load(man_path)
    cfg = load(cfg_path)
    eval_bytes = eval_path.read_bytes()
    ev = json.loads(eval_bytes)

    for field in ("task_id", "run_id"):
        check(run[field] == prov[field] == man[field] == ev[field], f"{field} mismatch across JSON records")
    check(cfg["task_id"] == TASK_ID, "config task_id mismatch")
    check(run["task_id"] == TASK_ID and run["run_id"] == RUN_ID, "unexpected task/run ID")

    cfg_sha = sha256_bytes(cfg_path.read_bytes())
    check(run["reconstructed_task_config_sha256"] == prov["reconstructed_task_config_sha256"] == cfg_sha, "config SHA-256 mismatch")

    check(len(eval_bytes) == prov["evaluation_bytes"] and sha256_bytes(eval_bytes) == prov["evaluation_sha256"], "evaluation.json SHA-256/size mismatch")
    rep_bytes = rep_path.read_bytes()
    check(len(rep_bytes) == prov["report_bytes"] and sha256_bytes(rep_bytes) == prov["report_sha256"], "REPORT.md SHA-256/size mismatch")

    check(ev.get("evaluation_status") == "completed", "evaluation_status must be completed")
    for stage in ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome"):
        st = ev.get(stage)
        check(isinstance(st, dict), f"missing stage {stage}")
        c, r = st.get("classification"), st.get("regression")
        check(c in (0, 1) and not isinstance(c, bool), f"invalid classification for {stage}")
        check(isinstance(r, (int, float)) and not isinstance(r, bool) and 0.0 <= r <= 10.0, f"invalid regression for {stage}")

    seen = set()
    for entry in prov["artifacts"]:
        name = entry["original_filename"]
        p = res_dir / entry["path"]
        check(p.exists(), f"missing artifact {entry['path']}")
        data = p.read_bytes()
        check(len(data) == entry["bytes"] and sha256_bytes(data) == entry["sha256"], f"hash/size mismatch {entry['path']}")
        for c in COMPONENTS:
            val = entry.get(c)
            check(isinstance(val, str) and bool(val) and "_" not in val, f"invalid component {c} in {name}")
        datetime.strptime(entry["timestamp_utc"], "%Y%m%dT%H%M%SZ")
        expected = "_".join(entry[c] for c in COMPONENTS) + Path(name).suffix.lower()
        check(len(p.stem.split("_")) == 6, f"expected 6 filename components for {p.name}")
        check(p.name == entry["stored_filename"] == expected, f"stored filename mismatch for {name}")
        check(entry["artifact_id"] == "sha256-" + entry["sha256"][:16], f"artifact_id mismatch for {name}")
        check(entry["run_reference"] == RUN_ID.lower(), f"run_reference mismatch for {name}")
        check(p.name not in seen, f"duplicate artifact {p.name}")
        seen.add(p.name)

    check("execution_routing" in run and "execution_routing" in prov, "missing structured execution_routing")
    print(f"PASS: {TASK_ID}/{RUN_ID} — {len(seen)} strict 6-component artifacts, hashes, IDs, provenance, and 4-stage evaluation verified.")


if __name__ == "__main__":
    main()
