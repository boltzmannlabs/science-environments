#!/usr/bin/env python3
"""Validate metalloenzyme-optimization layout, config/run/result traceability, artifacts, and evaluations."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ART_PAT = re.compile(
    r"^[a-z0-9-]+_[a-z0-9-]+_\d{8}T\d{6}Z_[a-z0-9-]+_[a-z0-9.-]+_[a-z0-9._-]+\.[a-z0-9]+$"
)
PATH_PAT = re.compile(r"(/(?:ho" + r"me|Us" + r"ers)/[A-Za-z0-9_.-]+|\.sci/pro" + r"files/)")
SECRET_PAT = re.compile(
    r"(AIza[0-9A-Za-z_-]{20,}|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY)",
    re.I,
)
WIN_BAD = re.compile(r'[<>:"\\|?* ]')
EVAL_STAGES = ("hypothesis_generation", "workflow_planning", "workflow_execution", "outcome")

checks = 0


def require(cond: bool, msg: str) -> None:
    global checks
    checks += 1
    if not cond:
        raise AssertionError(msg)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    # 1. Required top-level layout
    for req in [
        "README.md",
        "ENVIRONMENT_SPEC.md",
        "STATUS.md",
        "MODELS_AND_TOOLS.md",
        "config/tasks/TASK-001.json",
        "tasks/TASK-001-multicopper-laccase-turnover-optimization/task.md",
        "runs/TASK-001",
        "results/TASK-001",
        "benchmark/definitions/TASK-001.md",
        "benchmark/reference_data/TASK-001/reference.md",
        "benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md",
        "scripts/validate_environment.py",
    ]:
        require((ROOT / req).exists(), f"missing required entry: {req}")

    # 2. Only executed TASK-001 present (no unrun task dirs) and no subdirs in config/tasks/
    task_dirs = sorted([d.name for d in (ROOT / "tasks").iterdir() if d.is_dir()])
    require(task_dirs == ["TASK-001-multicopper-laccase-turnover-optimization"], f"unexpected task dirs: {task_dirs}")
    cfg_subdirs = [p.name for p in (ROOT / "config/tasks").iterdir() if p.is_dir()]
    require(not cfg_subdirs, f"unexpected subdirs in config/tasks/: {cfg_subdirs}")
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    require("config/tasks/TASK-001.json" in readme_txt or "tasks/TASK-001.json" in readme_txt, "README.md must document tasks/TASK-001.json")
    require("config/tasks/TASK-001/" not in readme_txt and "tasks/TASK-001/" not in readme_txt, "README.md must not reference old config/tasks/TASK-001/ path")

    # 3. Hygiene: no empty dirs, no 0-byte or whitespace-only files, no local path leaks, no secrets, no bad names
    file_count = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        p = Path(dirpath)
        require(bool(dirnames or filenames), f"empty directory: {p.relative_to(ROOT)}")
        seen: dict[str, str] = {}
        for name in dirnames + filenames:
            require(not WIN_BAD.search(name) and not name.endswith((" ", ".")), f"bad filename: {p.relative_to(ROOT)}/{name}")
            low = name.lower()
            require(low not in seen, f"case-only collision: {p.relative_to(ROOT)}/{name}")
            seen[low] = name
        for fn in filenames:
            file_count += 1
            fp = p / fn
            require(fp.stat().st_size > 0, f"zero-byte file: {fp.relative_to(ROOT)}")
            try:
                txt = fp.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            require(bool(txt.strip()), f"whitespace-only file: {fp.relative_to(ROOT)}")
            require(not PATH_PAT.search(txt), f"local path leak: {fp.relative_to(ROOT)}")
            require(not SECRET_PAT.search(txt), f"secret leak: {fp.relative_to(ROOT)}")

    # 4. TASK-001 traceability, provenance, artifacts, and evaluation.json
    tid = "TASK-001"
    rid = "run_001_balac_screen_qmmm_20261201_093751_5f2f73"
    cfg_p = ROOT / "config/tasks" / f"{tid}.json"
    run_dir = ROOT / "runs" / tid / rid
    res_dir = ROOT / "results" / tid / rid

    cfg = json.loads(cfg_p.read_text())
    cfg_sha = sha256(cfg_p)
    rjson = json.loads((run_dir / "run.json").read_text())
    resolved_p = run_dir / "resolved_config.json"
    require(resolved_p.is_file(), "missing resolved_config.json")
    resolved_sha = sha256(resolved_p)
    res_rjson = json.loads((res_dir / "run.json").read_text())
    im = json.loads((run_dir / "input_manifest.json").read_text())
    prov = json.loads((res_dir / "provenance.json").read_text())
    ev = json.loads((res_dir / "evaluation.json").read_text())

    require(
        cfg["task_id"] == rjson["task_id"] == res_rjson["task_id"] == im["task_id"] == prov["task_id"] == ev["task_id"] == tid,
        "task_id mismatch across records",
    )
    require(
        rjson["run_id"] == res_rjson["run_id"] == im["run_id"] == prov["run_id"] == ev["run_id"] == rid,
        "run_id mismatch across records",
    )
    require(rjson["config_path"] == "config/tasks/TASK-001.json", "unexpected config_path in run.json")
    require(rjson["config_sha256"] == prov["config_hash"] == cfg_sha, "task config SHA-256 mismatch")
    require(rjson["resolved_config_sha256"] == prov["resolved_config_hash"] == resolved_sha, "resolved config SHA-256 mismatch")
    require("code_commit" in rjson and bool(rjson["code_commit"]), "run.json missing code_commit")
    require("model" in rjson and "tools" in rjson and len(rjson["tools"]) > 0, "run.json missing model/tools provenance")

    for inp in im["inputs"]:
        ip = run_dir / inp["path"]
        require(ip.is_file() and sha256(ip) == inp["sha256"], f"input hash mismatch: {inp['path']}")

    disk_arts = {f.name for f in (res_dir / "artifacts").iterdir() if f.is_file()}
    prov_arts = {a["stored_filename"] for a in prov["artifacts"]}
    require(disk_arts == prov_arts and len(disk_arts) == 22, f"artifacts mismatch provenance ({len(disk_arts)})")
    for a in prov["artifacts"]:
        fn = a["stored_filename"]
        require(bool(ART_PAT.match(fn)), f"invalid artifact filename: {fn}")
        require(bool(a.get("original_filename")), f"missing original_filename: {fn}")
        ap = res_dir / a["relative_path"]
        require(ap.is_file() and sha256(ap) == a["sha256"], f"artifact hash mismatch: {fn}")

    disk_top = {f.name for f in res_dir.iterdir() if f.is_file() and f.name != "provenance.json"}
    prov_top = {r["path"] for r in prov["result_records"]}
    require(disk_top == prov_top, f"result_records mismatch disk files: {disk_top ^ prov_top}")
    for r in prov["result_records"]:
        fp = res_dir / r["path"]
        require(fp.is_file() and sha256(fp) == r["sha256"], f"result_record hash mismatch: {r['path']}")

    require(set(ev.keys()) == {"task_id", "run_id", "evaluation_status", *EVAL_STAGES}, "unexpected evaluation.json keys")
    for st in EVAL_STAGES:
        obj = ev[st]
        require(isinstance(obj, dict) and set(obj.keys()) == {"classification", "regression"}, f"invalid keys in {st}")
        c, reg = obj["classification"], obj["regression"]
        require(type(c) is int and c in (0, 1), f"invalid classification in {st}: {c!r}")
        require(type(reg) in (int, float) and 0.0 <= reg <= 10.0, f"invalid regression in {st}: {reg!r}")

    # 5. Internal Markdown link check
    md_links = 0
    for md in sorted(ROOT.rglob("*.md")):
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = link.split("#", 1)[0]
            if target:
                require((md.parent / target).resolve().exists(), f"broken MD link: {md.relative_to(ROOT)} -> {link}")
                md_links += 1

    print(f"PASS: {checks} checks passed ({file_count} files, {len(disk_arts)} artifacts, {md_links} internal Markdown links).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
