#!/usr/bin/env python3
"""Archival validation for the Proteomics_analysis environment.

Checks that the published archive is internally consistent: required files are
present, JSON and Python files parse, identifiers match folder names, recorded
SHA-256 checksums match the files on disk, local links resolve, no private
paths are published, and the documented historical limitations are still
present.

SCOPE: this is an ARCHIVAL check only. It never runs an analysis script or a
benchmark evaluation, and a pass says nothing about scientific correctness.
Python files are parsed with ast.parse (not imported or executed). The optional
--evaluator-help flag runs each evaluator with --help only, which imports its
helper modules but performs no scoring.

Usage (from the repository root or anywhere):
    python3 environments/Proteomics_analysis/tests/validate_archive.py
    python3 environments/Proteomics_analysis/tests/validate_archive.py --json report.json
    python3 environments/Proteomics_analysis/tests/validate_archive.py --evaluator-help
    python3 environments/Proteomics_analysis/tests/validate_archive.py --hash STATUS.md

Exit status: 0 if every check passes, 1 if any check fails.
Requires only the Python standard library (Python 3.8+).
"""
import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ENV = Path(__file__).resolve().parent.parent  # environments/Proteomics_analysis

RUN_FILES = ["run.json", "input_manifest.json", "script_manifest.json",
             "execution_evidence.json", "logs/execution_events.jsonl"]
RESULT_FILES = ["REPORT.md", "provenance.json"]
RESULT_DIRS = ["artifacts", "evaluation"]
PRIVATE_PATTERNS = [r"/home/[A-Za-z0-9_.-]+", r"/Users/[A-Za-z0-9_.-]+", r"/root/",
                    r"[A-Za-z]:\\\\Users\\\\", r"\.sci/profiles"]
TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".txt", ".yaml", ".yml", ".toml", ".cfg"}
SKIP_DIRS = {".git", "__pycache__", "work"}
POST_RECORD = ENV / "tests" / "post_record_changes.json"
OVERRIDES = ("PROTEOMICS_INPUT", "PROTEOMICS_OUTPUT", "PROTEOMICS_WORKDIR")


class Report:
    def __init__(self):
        self.checks = {}

    def add(self, check, ok, detail=None):
        c = self.checks.setdefault(check, {"passed": 0, "failed": 0, "failures": []})
        if ok:
            c["passed"] += 1
        else:
            c["failed"] += 1
            c["failures"].append(detail)

    @property
    def ok(self):
        return all(c["failed"] == 0 for c in self.checks.values())


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(p):
    return str(Path(p).relative_to(ENV))


def files(suffixes=None):
    for p in sorted(ENV.rglob("*")):
        if p.is_file() and not (set(p.relative_to(ENV).parts) & SKIP_DIRS):
            if suffixes is None or p.suffix in suffixes:
                yield p


def load_json(path, report):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        report.add("json_syntax", False, f"{rel(path)}: {e}")
        return None


def discover_runs():
    return sorted((p.parent.parent.name, p.parent.name) for p in (ENV / "runs").glob("*/*/run.json"))


# ---------------------------------------------------------------- checks

def check_structure(report, runs):
    tasks = sorted({t for t, _ in runs})
    for t in tasks:
        for p in [f"tasks/{t}/task.md", f"benchmark/definitions/{t}/README.md",
                  f"benchmark/evaluation/{t}/evaluation.py"]:
            report.add("structure", (ENV / p).is_file(), f"missing {p}")
        inputs = [q for q in (ENV / "tasks" / t).glob("*") if q.is_file() and q.name != "task.md"]
        report.add("structure", bool(inputs), f"no input dataset in tasks/{t}/")
    for t, r in runs:
        for f in RUN_FILES:
            report.add("structure", (ENV / "runs" / t / r / f).is_file(), f"missing runs/{t}/{r}/{f}")
        for f in RESULT_FILES:
            report.add("structure", (ENV / "results" / t / r / f).is_file(), f"missing results/{t}/{r}/{f}")
        for d in RESULT_DIRS:
            dd = ENV / "results" / t / r / d
            report.add("structure", dd.is_dir() and any(dd.iterdir()), f"missing or empty results/{t}/{r}/{d}/")
        report.add("structure", (ENV / "scripts" / t / r).is_dir(), f"missing scripts/{t}/{r}/")
    return tasks


def check_json_syntax(report):
    for p in files({".json"}):
        try:
            json.loads(p.read_text(encoding="utf-8"))
            report.add("json_syntax", True)
        except ValueError as e:
            report.add("json_syntax", False, f"{rel(p)}: {e}")
    for p in files({".jsonl"}):
        bad = []
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip():
                try:
                    json.loads(line)
                except ValueError as e:
                    bad.append(f"line {i}: {e}")
        report.add("json_syntax", not bad, f"{rel(p)}: {bad[:3]}")


def check_python_syntax(report):
    for p in files({".py"}):
        try:
            ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
            report.add("python_syntax", True)
        except SyntaxError as e:
            report.add("python_syntax", False, f"{rel(p)}:{e.lineno}: {e.msg}")


def check_identifiers(report, runs):
    for t, r in runs:
        records = {f"runs/{t}/{r}/{f}": ENV / "runs" / t / r / f for f in RUN_FILES[:4]}
        records[f"results/{t}/{r}/provenance.json"] = ENV / "results" / t / r / "provenance.json"
        for name, p in records.items():
            d = load_json(p, report) if p.is_file() else None
            if d is None:
                continue
            report.add("identifiers", d.get("task_id") == t, f"{name}: task_id {d.get('task_id')!r} != folder {t!r}")
            report.add("identifiers", d.get("run_id") == r, f"{name}: run_id {d.get('run_id')!r} != folder {r!r}")
            if "task_folder" in d:
                report.add("identifiers", d["task_folder"] == t, f"{name}: task_folder {d['task_folder']!r} != {t!r}")
        run = load_json(ENV / "runs" / t / r / "run.json", report) or {}
        if "result_path" in run:
            report.add("identifiers", run["result_path"] == f"results/{t}/{r}",
                       f"runs/{t}/{r}/run.json: result_path {run['result_path']!r}")
        ev_log = ENV / "runs" / t / r / "logs" / "execution_events.jsonl"
        if ev_log.is_file():
            report.add("identifiers", ev_log.stat().st_size > 0, f"{rel(ev_log)} is empty")


def _pairs(obj, ctx=""):
    """Yield (path, expected_sha, where) for every recorded checksum in a JSON record."""
    if isinstance(obj, dict):
        if isinstance(obj.get("path"), str) and isinstance(obj.get("sha256"), str):
            yield obj["path"], obj["sha256"], ctx
        for k, v in obj.items():
            if k.endswith("_path") and isinstance(v, str):
                s = obj.get(k[:-5] + "_sha256")
                if isinstance(s, str):
                    yield v, s, f"{ctx}.{k}"
            yield from _pairs(v, f"{ctx}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _pairs(v, f"{ctx}[{i}]")


def _resolve(path_str, base_dirs):
    for b in base_dirs:
        p = (b / path_str).resolve()
        if p.is_file():
            return p
    return None


def check_checksums(report, runs):
    for t, r in runs:
        result_dir = ENV / "results" / t / r
        records = [ENV / "runs" / t / r / f for f in RUN_FILES[:4]] + [result_dir / "provenance.json"]
        for rec in records:
            d = load_json(rec, report) if rec.is_file() else None
            if d is None:
                continue
            # provenance artifact paths are relative to the result directory
            bases = [result_dir, ENV] if rec.name == "provenance.json" else [ENV, result_dir]
            for path_str, expected, where in _pairs(d):
                p = _resolve(path_str, bases)
                if p is None:
                    report.add("checksums", False, f"{rel(rec)}{where}: file not found: {path_str}")
                    continue
                if p == rec.resolve():
                    continue  # a record cannot contain its own hash
                actual = sha256(p)
                report.add("checksums", actual == expected,
                           f"{rel(rec)}{where}: {path_str} sha256 {actual[:12]}… != recorded {expected[:12]}…")
        # cross-record hashes that are not written as *_path/*_sha256 pairs
        prov = load_json(result_dir / "provenance.json", report) or {}
        run_json = ENV / "runs" / t / r / "run.json"
        if "run_record_sha256" in prov and run_json.is_file():
            report.add("checksums", sha256(run_json) == prov["run_record_sha256"],
                       f"results/{t}/{r}/provenance.json: run_record_sha256 does not match runs/{t}/{r}/run.json")
        for rec in (run_json, result_dir / "provenance.json"):
            d = load_json(rec, report) if rec.is_file() else {}
            if d and "task_definition_sha256" in d:
                report.add("checksums", sha256(ENV / "tasks" / t / "task.md") == d["task_definition_sha256"],
                           f"{rel(rec)}: task_definition_sha256 does not match tasks/{t}/task.md")


def post_record_hashes(report):
    """Files deliberately edited after the migration/sanitization records (e.g. docs), with their reason."""
    if not POST_RECORD.is_file():
        return {}
    d = load_json(POST_RECORD, report) or {}
    out = {}
    for e in d.get("files", []):
        ok = bool(e.get("path")) and bool(e.get("sha256")) and bool(str(e.get("reason", "")).strip())
        report.add("post_record_register", ok, f"tests/post_record_changes.json: entry needs path, sha256 and reason: {e}")
        if ok:
            out[e["path"]] = e["sha256"]
    return out


def check_sanitization_record(report, post):
    p = ENV / "runs" / "sanitization.json"
    d = load_json(p, report) if p.is_file() else None
    report.add("sanitization_record", d is not None, "runs/sanitization.json missing or unreadable")
    if not d:
        return
    for key in ("changed_files", "code_changes", "report_changes"):
        for e in d.get(key, []):
            path_str = e.get("path")
            expected = e.get("published_sha256") or e.get("sha256_after")
            if not path_str or not expected:
                continue
            f = ENV / path_str
            if not f.is_file():
                report.add("sanitization_record", False, f"{key}: file not found: {path_str}")
                continue
            actual = sha256(f)
            report.add("sanitization_record", actual == expected or post.get(path_str) == actual,
                       f"{key}: {path_str} sha256 {actual[:12]}… != published {expected[:12]}… and not "
                       "registered in tests/post_record_changes.json")


def check_migration_map(report, post):
    p = ENV / "runs" / "migration_map.json"
    d = load_json(p, report) if p.is_file() else None
    report.add("migration_map", d is not None, "runs/migration_map.json missing or unreadable")
    if not d:
        return
    later = {}
    s = load_json(ENV / "runs" / "sanitization.json", report) or {}
    for key in ("changed_files", "code_changes", "report_changes"):
        for e in s.get(key, []):
            if e.get("path"):
                later[e["path"]] = e.get("published_sha256") or e.get("sha256_after")
    for e in d.get("files", []):
        new = e.get("new_path")
        if not new:
            continue
        f = ENV / new
        if not f.is_file():
            report.add("migration_map", False, f"mapped file not found: {new}")
            continue
        expected = e.get("sha256_after")
        if not expected:
            report.add("migration_map", True)
            continue
        actual = sha256(f)
        # A file may legitimately have changed again in the later sanitization step.
        ok = actual == expected or later.get(new) == actual or post.get(new) == actual
        report.add("migration_map", ok, f"{new}: sha256 {actual[:12]}… matches neither the migration "
                                        f"record ({expected[:12]}…), the sanitization record, nor "
                                        "tests/post_record_changes.json")
        if e.get("content_preserved") is True and e.get("sha256_before"):
            report.add("migration_map", e["sha256_before"] == expected,
                       f"{new}: marked content_preserved but sha256_before != sha256_after")


def check_path_bindings(report):
    """Static check of the scripts edited for publication: overrides present, no absolute paths.

    The scripts are parsed, never imported or run."""
    d = load_json(ENV / "runs" / "sanitization.json", report) or {}
    for e in d.get("code_changes", []):
        p = ENV / e.get("path", "")
        if not p.is_file():
            report.add("path_bindings", False, f"edited script not found: {e.get('path')}")
            continue
        src = p.read_text(encoding="utf-8")
        missing = [v for v in OVERRIDES if v not in src]
        report.add("path_bindings", not missing, f"{rel(p)}: missing override(s) {missing}")
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue  # reported by python_syntax
        absolute = sorted({n.value for n in ast.walk(tree) if isinstance(n, ast.Constant)
                           and isinstance(n.value, str) and re.match(r"^(/[\w.-]+){2,}/?$", n.value)})
        report.add("path_bindings", not absolute, f"{rel(p)}: absolute path literal(s) {absolute[:3]}")


LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def check_links(report):
    for p in files({".md"}):
        for target in LINK.findall(p.read_text(encoding="utf-8")):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue  # external URL, mailto: or in-page anchor
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            ok = (p.parent / path_part).resolve().exists()
            report.add("links", ok, f"{rel(p)}: broken link -> {target}")


def check_privacy(report):
    pats = [re.compile(x) for x in PRIVATE_PATTERNS]
    for p in files(TEXT_SUFFIXES):
        if p.resolve() in (Path(__file__).resolve(), (ENV / "tests" / "README.md").resolve()):
            continue  # these two files name the patterns being searched for
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        hits = sorted({m.group(0) for pat in pats for m in pat.finditer(text)})
        report.add("privacy", not hits, f"{rel(p)}: possible private path(s) {hits[:3]}")


def check_limitations(report, runs):
    """The historical limitations must remain explicit in every record and in the docs."""
    for t, r in runs:
        for f in ("run.json", "input_manifest.json", "script_manifest.json"):
            d = load_json(ENV / "runs" / t / r / f, report) or {}
            lim = d.get("limitations")
            report.add("limitations", isinstance(lim, list) and any(str(x).strip() for x in lim),
                       f"runs/{t}/{r}/{f}: 'limitations' missing or empty")
        prov = load_json(ENV / "results" / t / r / "provenance.json", report) or {}
        lim = prov.get("limitations")
        report.add("limitations", isinstance(lim, list) and any(str(x).strip() for x in lim),
                   f"results/{t}/{r}/provenance.json: 'limitations' missing or empty")
        run = load_json(ENV / "runs" / t / r / "run.json", report) or {}
        report.add("limitations", run.get("status") == "historical_import",
                   f"runs/{t}/{r}/run.json: status should stay 'historical_import' (got {run.get('status')!r})")
        cfg = run.get("configuration", {})
        if cfg.get("resolved_snapshot_available") is False:
            report.add("limitations", bool(str(cfg.get("note", "")).strip()),
                       f"runs/{t}/{r}/run.json: runtime snapshot unavailable but no explanatory note")
        for log in run.get("logs", []):
            report.add("limitations", log.get("kind") == "reconstructed_message_event_index",
                       f"runs/{t}/{r}/run.json: log kind must state it is a reconstructed index")
    required = {
        # code_commit is null and runtime snapshots are absent for every run; the docs must say so
        "STATUS.md": ["Known limitations", "code revisions", "runtime", "reconstructed", "scientific"],
        "runs/README.md": ["not an original terminal log", "historical_import", "remain unknown"],
        "ENVIRONMENT_SPEC.md": ["does not establish scientific correctness"],
    }
    for doc, phrases in required.items():
        text = (ENV / doc).read_text(encoding="utf-8") if (ENV / doc).is_file() else ""
        for ph in phrases:
            report.add("limitations", ph.lower() in text.lower(), f"{doc}: expected statement containing {ph!r}")


def check_evaluator_help(report, tasks):
    for t in tasks:
        d = ENV / "benchmark" / "evaluation" / t
        try:
            out = subprocess.run([sys.executable, "-B", "evaluation.py", "--help"], cwd=d,
                                 capture_output=True, text=True, timeout=120)
            report.add("evaluator_help", out.returncode == 0,
                       f"benchmark/evaluation/{t}/evaluation.py --help exited {out.returncode}: "
                       f"{(out.stderr or out.stdout).strip().splitlines()[-1:]}")
        except (OSError, subprocess.TimeoutExpired) as e:
            report.add("evaluator_help", False, f"benchmark/evaluation/{t}: {e}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--json", metavar="FILE", help="also write the full report as JSON")
    ap.add_argument("--hash", nargs="+", metavar="PATH",
                    help="print the SHA-256 of files (paths relative to the environment) and exit; "
                         "use it to fill tests/post_record_changes.json")
    ap.add_argument("--evaluator-help", action="store_true",
                    help="also run each evaluator with --help (imports helpers; needs numpy/pandas/scipy)")
    a = ap.parse_args()
    if a.hash:
        for h in a.hash:
            print(f"{sha256(ENV / h)}  {h}")
        return

    report = Report()
    post = post_record_hashes(report)
    runs = discover_runs()
    tasks = check_structure(report, runs)
    check_json_syntax(report)
    check_python_syntax(report)
    check_identifiers(report, runs)
    check_checksums(report, runs)
    check_sanitization_record(report, post)
    check_migration_map(report, post)
    check_path_bindings(report)
    check_links(report)
    check_privacy(report)
    check_limitations(report, runs)
    if a.evaluator_help:
        check_evaluator_help(report, tasks)

    print("ARCHIVAL VALIDATION ONLY - no analysis or benchmark evaluation was executed.")
    print(f"Environment: {ENV.name}   tasks: {len(tasks)}   runs: {len(runs)}\n")
    for name, c in report.checks.items():
        status = "PASS" if c["failed"] == 0 else "FAIL"
        print(f"{status}  {name:<20} {c['passed']} passed, {c['failed']} failed")
        for f in c["failures"][:20]:
            print(f"        - {f}")
        if c["failed"] > 20:
            print(f"        ... {c['failed'] - 20} more (see --json)")
    print("\nOVERALL:", "PASS" if report.ok else "FAIL")
    if a.json:
        Path(a.json).write_text(json.dumps({
            "scope": "archival validation only; no scientific re-execution or benchmark re-scoring",
            "environment": ENV.name, "tasks": tasks, "runs": [f"{t}/{r}" for t, r in runs],
            "overall_pass": report.ok, "checks": report.checks}, indent=2) + "\n")
    sys.exit(0 if report.ok else 1)


if __name__ == "__main__":
    main()
