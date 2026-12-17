#!/usr/bin/env python3
"""Validate ph_dependent_ag_release layout, traceability, timestamps, artifacts, and evaluations."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {
    "tooling",
    "equilibration",
    "representatives_pdb",
    "software_validation",
    "restart_validation_20261203",
    "restart_validation_live_20261203",
    "resume_audit_20261203",
    "01_panel",
    "01_panel_fixed",
    "02_physics",
    "03_openmm",
    "04_results",
    "05_ph_pdbs",
    "07_systems",
    "08_cphmd_attempt",
    "08_long_metad",
    "08_long_metad_v2",
    "08_long_metad_v4_smoke",
    "sim",
    "ph6",
    "ph74",
    "conv_ph6",
    "conv_ph74",
    "prepared",
    "outputs",
    "__pycache__",
}
BIN_EXTS = {
    ".npy", ".npz", ".xtc", ".trr", ".cpt", ".edr", ".tng", ".xvg", ".prmtop",
    ".pdb", ".cif", ".png", ".jpg", ".pdf", ".zip", ".gz", ".so", ".pyc", ".o", ".a", ".xml",
}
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


def parse_iso(value: str | None) -> datetime | None:
    if value is None or value == "unavailable":
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def main() -> int:
    # 1. Required top-level files and directories
    for req in [
        "README.md",
        "ENVIRONMENT_SPEC.md",
        "STATUS.md",
        "MODELS_AND_TOOLS.md",
        "config",
        "tasks",
        "runs",
        "results",
        "benchmark",
        "scripts/validate_environment.py",
        "src",
        "tests",
    ]:
        require((ROOT / req).exists(), f"missing required entry: {req}")

    # 2. Task definitions (TASK-001..TASK-005)
    task_dirs = sorted([p for p in (ROOT / "tasks").iterdir() if p.is_dir()])
    require(len(task_dirs) == 5, f"expected 5 task directories, found {len(task_dirs)}")
    for td in task_dirs:
        require((td / "task.md").is_file(), f"missing task.md in {td.name}")

    # 3. Task-level configs live at config/tasks/<TASK-ID>.json (no run subdirs in config/tasks/)
    cfg_tasks_dir = ROOT / "config/tasks"
    require(cfg_tasks_dir.is_dir(), "config/tasks directory missing")
    cfg_subdirs = [p.name for p in cfg_tasks_dir.iterdir() if p.is_dir()]
    require(not cfg_subdirs, f"unexpected subdirectories in config/tasks/: {cfg_subdirs}")
    for tid in ["TASK-001", "TASK-002"]:
        cfg_p = cfg_tasks_dir / f"{tid}.json"
        require(cfg_p.is_file(), f"missing task config: config/tasks/{tid}.json")
        cfg = json.loads(cfg_p.read_text())
        require(cfg.get("task_id") == tid, f"task_id mismatch in {cfg_p.name}")

    # 3b. Ensure no run-specific TASK-* folders remain under src/
    src_task_dirs = [p.name for p in (ROOT / "src").iterdir() if p.is_dir() and p.name.startswith("TASK-")]
    require(not src_task_dirs, f"run-specific directories must not live under src/: {src_task_dirs}")

    # 4. Run, result, provenance, timestamp, artifact, and evaluation checks
    executed_runs = [
        ("TASK-001", "run_001_final"),
        ("TASK-001", "run_002_nonmd"),
        ("TASK-001", "run_003_server"),
        ("TASK-002", "run_001_final"),
        ("TASK-002", "run_002_nonmd"),
    ]
    for tid, rid in executed_runs:
        cfg_p = ROOT / "config/tasks" / f"{tid}.json"
        cfg_sha = sha256(cfg_p)
        run_dir = ROOT / "runs" / tid / rid
        res_dir = ROOT / "results" / tid / rid

        require((run_dir / "run.json").is_file(), f"missing run.json for {tid}/{rid}")
        require((run_dir / "resolved_config.json").is_file(), f"missing resolved_config.json for {tid}/{rid}")
        require((run_dir / "input_manifest.json").is_file(), f"missing input_manifest.json for {tid}/{rid}")
        require((res_dir / "REPORT.md").is_file(), f"missing REPORT.md for {tid}/{rid}")
        require((res_dir / "provenance.json").is_file(), f"missing provenance.json for {tid}/{rid}")
        require((res_dir / "evaluation.json").is_file(), f"missing evaluation.json for {tid}/{rid}")
        require((res_dir / "artifacts").is_dir(), f"missing artifacts/ for {tid}/{rid}")

        rjson = json.loads((run_dir / "run.json").read_text())
        im = json.loads((run_dir / "input_manifest.json").read_text())
        prov = json.loads((res_dir / "provenance.json").read_text())
        ev = json.loads((res_dir / "evaluation.json").read_text())

        require(
            rjson["task_id"] == im["task_id"] == prov["task_id"] == ev["task_id"] == tid,
            f"{tid}/{rid}: task_id mismatch",
        )
        require(
            rjson["run_id"] == im["run_id"] == prov["run_id"] == ev["run_id"] == rid,
            f"{tid}/{rid}: run_id mismatch",
        )
        require(
            rjson["config_path"] == f"config/tasks/{tid}.json"
            and rjson["config_sha256"] == prov["config_hash"] == cfg_sha,
            f"{tid}/{rid}: task config hash mismatch",
        )
        resolved_sha = sha256(run_dir / "resolved_config.json")
        require(
            rjson.get("resolved_config_sha256") == prov.get("resolved_config_hash") == resolved_sha,
            f"{tid}/{rid}: resolved config hash mismatch",
        )
        require((res_dir / prov["config_path"]).resolve() == cfg_p.resolve(), f"{tid}/{rid}: config_path broken")
        require((res_dir / prov["run_record"]).resolve() == (run_dir / "run.json").resolve(), f"{tid}/{rid}: run_record broken")
        require((res_dir / prov["input_manifest"]).resolve() == (run_dir / "input_manifest.json").resolve(), f"{tid}/{rid}: input_manifest broken")

        # Timestamp chronological order check
        t_start = parse_iso(rjson.get("started_at"))
        t_end = parse_iso(rjson.get("completed_at"))
        if t_start is not None and t_end is not None:
            require(t_end >= t_start, f"{tid}/{rid}: completed_at ({t_end}) precedes started_at ({t_start})")

        # Artifacts naming & SHA-256 verification
        disk_arts = {f.name for f in (res_dir / "artifacts").iterdir() if f.is_file()}
        prov_arts = {a["stored_filename"] for a in prov["artifacts"]}
        require(disk_arts == prov_arts and len(disk_arts) > 0, f"{tid}/{rid}: artifacts mismatch provenance")
        for a in prov["artifacts"]:
            fn = a["stored_filename"]
            require(bool(ART_PAT.match(fn)), f"{tid}/{rid}: invalid artifact filename {fn}")
            require(bool(a.get("original_filename")), f"{tid}/{rid}: missing original_filename for {fn}")
            ap = res_dir / a["relative_path"]
            require(ap.is_file() and sha256(ap) == a["sha256"], f"{tid}/{rid}: artifact sha256 mismatch {fn}")

        # Result records SHA-256 verification
        for r in prov["result_records"]:
            fp = res_dir / r["path"]
            require(fp.is_file() and sha256(fp) == r["sha256"], f"{tid}/{rid}: result_record sha256 mismatch {r['path']}")

        # Four-stage evaluation.json schema check
        require(set(ev.keys()) == {"task_id", "run_id", "evaluation_status", *EVAL_STAGES}, f"{tid}/{rid}: eval keys invalid")
        for st in EVAL_STAGES:
            obj = ev[st]
            require(
                isinstance(obj, dict) and set(obj.keys()) == {"classification", "regression"},
                f"{tid}/{rid}: {st} invalid keys",
            )
            c, reg = obj["classification"], obj["regression"]
            require(type(c) is int and c in (0, 1), f"{tid}/{rid}: {st}.classification invalid ({c!r})")
            require(type(reg) in (int, float) and 0.0 <= reg <= 10.0, f"{tid}/{rid}: {st}.regression invalid ({reg!r})")

    # 5. Tracked tree hygiene: no empty dirs, no 0-byte files, no local paths, no secrets, no broken MD links
    for base_name in ["config", "tasks", "runs", "results", "benchmark", "docs", "scripts", "src", "tests"]:
        base = ROOT / base_name
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            p = Path(dirpath)
            is_r3 = str(p.relative_to(ROOT)) == "runs/TASK-001/run_003_server"
            require(bool(dirnames or filenames), f"empty directory: {p.relative_to(ROOT)}")
            dirnames[:] = [
                d for d in dirnames
                if d not in SKIP_DIRS and not d.startswith("systems") and not (is_r3 and d == "prepared")
            ]
            seen: dict[str, str] = {}
            for name in dirnames + filenames:
                if name.endswith(".npy"):
                    continue
                require(not WIN_BAD.search(name) and not name.endswith((" ", ".")), f"bad filename: {p.relative_to(ROOT)}/{name}")
                low = name.lower()
                require(low not in seen, f"case-only collision: {p.relative_to(ROOT)}/{name}")
                seen[low] = name
            for fn in filenames:
                fp = p / fn
                if fp.suffix.lower() in BIN_EXTS or fp.stat().st_size > 5 * 1024 * 1024:
                    continue
                require(fp.stat().st_size > 0, f"zero-byte file: {fp.relative_to(ROOT)}")
                try:
                    txt = fp.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                require(not PATH_PAT.search(txt), f"local path leak: {fp.relative_to(ROOT)}")
                require(not SECRET_PAT.search(txt), f"secret leak: {fp.relative_to(ROOT)}")
                if fp.suffix == ".md":
                    for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", txt):
                        if link.startswith(("http://", "https://", "#", "mailto:")):
                            continue
                        target = link.split("#", 1)[0]
                        if target:
                            require((fp.parent / target).resolve().exists(), f"broken link: {fp.relative_to(ROOT)} -> {link}")

    for md in ROOT.glob("*.md"):
        txt = md.read_text(encoding="utf-8")
        require(not PATH_PAT.search(txt), f"local path leak: {md.name}")
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", txt):
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = link.split("#", 1)[0]
            if target:
                require((md.parent / target).resolve().exists(), f"broken link: {md.name} -> {link}")

    print(f"PASS: {checks} checks passed in ph_dependent_ag_release.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
