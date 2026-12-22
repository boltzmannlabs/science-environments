#!/usr/bin/env python3
"""Validate ph_dependent_ag_release (TASK-001..TASK-005) layout, traceability, timestamps, artifacts, and evaluations."""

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
    "tooling", "equilibration", "representatives_pdb", "software_validation",
    "restart_validation_20261203", "restart_validation_live_20261203", "resume_audit_20261203",
    "01_panel", "01_panel_fixed", "02_physics", "03_openmm", "04_results", "05_ph_pdbs",
    "07_systems", "08_cphmd_attempt", "08_long_metad", "08_long_metad_v2", "08_long_metad_v4_smoke",
    "sim", "ph6", "ph74", "conv_ph6", "conv_ph74", "prepared", "outputs", "__pycache__",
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
    for req in [
        "README.md", "ENVIRONMENT_SPEC.md", "STATUS.md", "MODELS_AND_TOOLS.md",
        "config/tasks", "tasks", "runs", "results", "benchmark", "scripts/validate_environment.py", "src", "tests",
    ]:
        require((ROOT / req).exists(), f"missing required entry: {req}")

    src_task_dirs = [p.name for p in (ROOT / "src").iterdir() if p.is_dir() and p.name.startswith("TASK-")]
    require(not src_task_dirs, f"run-specific dirs under src/: {src_task_dirs}")

    cfg_subdirs = [p.name for p in (ROOT / "config/tasks").iterdir() if p.is_dir()]
    require(not cfg_subdirs, f"unexpected subdirs in config/tasks/: {cfg_subdirs}")

    total_arts = 0
    for tdir in sorted((ROOT / "results").glob("TASK-*")):
        tid = tdir.name
        cfg_p = ROOT / "config/tasks" / f"{tid}.json"
        require(cfg_p.is_file(), f"missing config/tasks/{tid}.json")
        cfg_sha = sha256(cfg_p)
        for res_dir in sorted(tdir.iterdir()):
            if not res_dir.is_dir():
                continue
            rid = res_dir.name
            run_dir = ROOT / "runs" / tid / rid
            for req in ["run.json", "resolved_config.json", "input_manifest.json"]:
                require((run_dir / req).is_file(), f"missing runs/{tid}/{rid}/{req}")
            for req in ["REPORT.md", "provenance.json", "evaluation.json"]:
                require((res_dir / req).is_file(), f"missing results/{tid}/{rid}/{req}")

            rj = json.loads((run_dir / "run.json").read_text())
            im = json.loads((run_dir / "input_manifest.json").read_text())
            prov = json.loads((res_dir / "provenance.json").read_text())
            ev = json.loads((res_dir / "evaluation.json").read_text())

            require(rj["task_id"] == im["task_id"] == prov["task_id"] == ev["task_id"] == tid, f"{tid}/{rid}: task_id mismatch")
            require(rj["run_id"] == im["run_id"] == prov["run_id"] == ev["run_id"] == rid, f"{tid}/{rid}: run_id mismatch")
            require(rj["config_path"] == f"config/tasks/{tid}.json" and rj["config_sha256"] == prov["config_hash"] == cfg_sha, f"{tid}/{rid}: config hash mismatch")
            require(rj["resolved_config_sha256"] == prov["resolved_config_hash"] == sha256(run_dir / "resolved_config.json"), f"{tid}/{rid}: resolved hash mismatch")
            require(bool(rj.get("code_commit")) and ("model" in rj or "tools" in rj), f"{tid}/{rid}: missing provenance in run.json")

            t0, t1 = parse_iso(rj.get("started_at")), parse_iso(rj.get("completed_at"))
            if t0 is not None and t1 is not None:
                require(t1 >= t0, f"{tid}/{rid}: completed_at < started_at")

            disk_arts = {f.name for f in (res_dir / "artifacts").iterdir() if f.is_file()}
            prov_arts = {a["stored_filename"] for a in prov["artifacts"]}
            require(disk_arts == prov_arts and len(disk_arts) > 0, f"{tid}/{rid}: artifacts mismatch")
            total_arts += len(disk_arts)
            ref_map = prov.get("run_reference_map")
            require(isinstance(ref_map, dict) and len(ref_map) >= 1, f"{tid}/{rid}: missing run_reference_map")
            for a in prov["artifacts"]:
                fn = a["stored_filename"]
                require(bool(ART_PAT.match(fn)) and bool(a.get("original_filename")), f"{tid}/{rid}: invalid artifact {fn}")
                run_ref = fn.split("_", 5)[3]
                require(a.get("run_reference") == run_ref and ref_map.get(run_ref) == rid, f"{tid}/{rid}: run_reference {run_ref!r} not mapped to {rid!r}")
                require(sha256(res_dir / a["relative_path"]) == a["sha256"], f"{tid}/{rid}: artifact SHA-256 mismatch {fn}")

            for rec in prov["result_records"]:
                fp = res_dir / rec["path"]
                require(fp.is_file() and sha256(fp) == rec["sha256"], f"{tid}/{rid}: result_record SHA-256 mismatch {rec['path']}")

            require(set(ev.keys()) == {"task_id", "run_id", "evaluation_status", *EVAL_STAGES}, f"{tid}/{rid}: eval keys invalid")
            for st in EVAL_STAGES:
                obj = ev[st]
                require(isinstance(obj, dict) and set(obj.keys()) == {"classification", "regression"}, f"{tid}/{rid}: {st} keys invalid")
                c, reg = obj["classification"], obj["regression"]
                require(c is None or (type(c) is int and c in (0, 1)), f"{tid}/{rid}: {st} cls invalid")
                require(reg is None or (isinstance(reg, (int, float)) and not isinstance(reg, bool) and 0 <= reg <= 10), f"{tid}/{rid}: {st} reg invalid")

    for base_name in ["config", "tasks", "runs", "results", "benchmark", "docs", "scripts", "src", "tests"]:
        base = ROOT / base_name
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            p = Path(dirpath)
            is_r3 = str(p.relative_to(ROOT)) == "runs/TASK-001/run_003_server"
            require(bool(dirnames or filenames), f"empty dir: {p.relative_to(ROOT)}")
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith("systems") and not (is_r3 and d == "prepared")]
            seen: dict[str, str] = {}
            for name in dirnames + filenames:
                if name.endswith(".npy"):
                    continue
                require(not WIN_BAD.search(name) and not name.endswith((" ", ".")), f"bad filename: {p.relative_to(ROOT)}/{name}")
                low = name.lower()
                require(low not in seen, f"case collision: {p.relative_to(ROOT)}/{name}")
                seen[low] = name
            for fn in filenames:
                fp = p / fn
                if fp.suffix.lower() in BIN_EXTS or fp.stat().st_size > 5 * 1024 * 1024:
                    continue
                require(fp.stat().st_size > 0, f"zero-byte: {fp.relative_to(ROOT)}")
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
                        t = link.split("#", 1)[0]
                        if t:
                            require((fp.parent / t).resolve().exists(), f"broken MD link: {fp.relative_to(ROOT)} -> {link}")

    print(f"PASS: {checks} checks passed ({total_arts} normalized artifacts) in ph_dependent_ag_release.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
