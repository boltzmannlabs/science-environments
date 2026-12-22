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
    for req in [
        "README.md",
        "ENVIRONMENT_SPEC.md",
        "STATUS.md",
        "MODELS_AND_TOOLS.md",
        "config/tasks",
        "tasks",
        "runs",
        "results",
        "benchmark",
        "scripts/validate_environment.py",
    ]:
        require((ROOT / req).exists(), f"missing required entry: {req}")

    cfg_subdirs = [p.name for p in (ROOT / "config/tasks").iterdir() if p.is_dir()]
    require(not cfg_subdirs, f"unexpected subdirs in config/tasks/: {cfg_subdirs}")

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

    total_arts = 0
    for tdir in sorted((ROOT / "results").glob("TASK-*")):
        tid = tdir.name
        cfg_p = ROOT / "config/tasks" / f"{tid}.json"
        require(cfg_p.is_file(), f"missing task config: config/tasks/{tid}.json")
        cfg = json.loads(cfg_p.read_text())
        cfg_sha = sha256(cfg_p)
        for res_dir in sorted(tdir.iterdir()):
            if not res_dir.is_dir():
                continue
            rid = res_dir.name
            run_dir = ROOT / "runs" / tid / rid
            require(run_dir.is_dir(), f"missing runs/{tid}/{rid}")
            for req in ["run.json", "resolved_config.json", "input_manifest.json"]:
                require((run_dir / req).is_file(), f"missing runs/{tid}/{rid}/{req}")
            for req in ["REPORT.md", "provenance.json", "evaluation.json"]:
                require((res_dir / req).is_file(), f"missing results/{tid}/{rid}/{req}")

            rjson = json.loads((run_dir / "run.json").read_text())
            resolved_sha = sha256(run_dir / "resolved_config.json")
            im = json.loads((run_dir / "input_manifest.json").read_text())
            prov = json.loads((res_dir / "provenance.json").read_text())
            ev = json.loads((res_dir / "evaluation.json").read_text())

            require(cfg["task_id"] == rjson["task_id"] == im["task_id"] == prov["task_id"] == ev["task_id"] == tid, f"{tid}/{rid}: task_id mismatch")
            require(rjson["run_id"] == im["run_id"] == prov["run_id"] == ev["run_id"] == rid, f"{tid}/{rid}: run_id mismatch")
            require(rjson["config_path"] == f"config/tasks/{tid}.json", f"{tid}/{rid}: config_path mismatch")
            require(rjson["config_sha256"] == prov["config_hash"] == cfg_sha, f"{tid}/{rid}: config SHA-256 mismatch")
            require(rjson["resolved_config_sha256"] == prov["resolved_config_hash"] == resolved_sha, f"{tid}/{rid}: resolved SHA-256 mismatch")
            require(bool(rjson.get("code_commit")), f"{tid}/{rid}: missing code_commit")
            require("model" in rjson and "tools" in rjson, f"{tid}/{rid}: missing model/tools")

            disk_arts = {f.name for f in (res_dir / "artifacts").iterdir() if f.is_file()}
            prov_arts = {a["stored_filename"] for a in prov["artifacts"]}
            require(disk_arts == prov_arts and len(disk_arts) > 0, f"{tid}/{rid}: artifacts mismatch provenance")
            total_arts += len(disk_arts)
            ref_map = prov.get("run_reference_map")
            require(isinstance(ref_map, dict) and len(ref_map) >= 1, f"{tid}/{rid}: missing run_reference_map")
            for a in prov["artifacts"]:
                fn = a["stored_filename"]
                require(bool(ART_PAT.match(fn)), f"{tid}/{rid}: invalid artifact name {fn}")
                run_ref = fn.split("_", 5)[3]
                require(a.get("run_reference") == run_ref and ref_map.get(run_ref) == rid, f"{tid}/{rid}: run_reference {run_ref!r} not mapped to {rid!r}")
                require(bool(a.get("original_filename")), f"{tid}/{rid}: missing original_filename")
                ap = res_dir / a["relative_path"]
                require(ap.is_file() and sha256(ap) == a["sha256"], f"{tid}/{rid}: artifact SHA-256 mismatch {fn}")

            for r in prov["result_records"]:
                fp = res_dir / r["path"]
                require(fp.is_file() and sha256(fp) == r["sha256"], f"{tid}/{rid}: result_record SHA-256 mismatch {r['path']}")

            require(set(ev.keys()) == {"task_id", "run_id", "evaluation_status", *EVAL_STAGES}, f"{tid}/{rid}: eval keys invalid")
            for st in EVAL_STAGES:
                obj = ev[st]
                require(isinstance(obj, dict) and set(obj.keys()) == {"classification", "regression"}, f"{tid}/{rid}: {st} keys invalid")
                c, reg = obj["classification"], obj["regression"]
                require(c is None or (type(c) is int and c in (0, 1)), f"{tid}/{rid}: {st}.cls invalid")
                require(reg is None or (isinstance(reg, (int, float)) and not isinstance(reg, bool) and 0.0 <= reg <= 10.0), f"{tid}/{rid}: {st}.reg invalid")

    md_links = 0
    for md in sorted(ROOT.rglob("*.md")):
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = link.split("#", 1)[0]
            if target:
                require((md.parent / target).resolve().exists(), f"broken MD link: {md.relative_to(ROOT)} -> {link}")
                md_links += 1

    print(f"PASS: {checks} checks passed ({file_count} files, {total_arts} artifacts, {md_links} internal Markdown links).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
