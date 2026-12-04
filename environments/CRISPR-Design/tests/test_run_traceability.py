#!/usr/bin/env python3
"""Run traceability and comparison-integrity tests for CRISPR-Design benchmark evidence.

Standard library only. Checks that every benchmark execution in
benchmark/run_registry.json is linked to an existing task, configuration, run
metadata and result; that no run directory is unregistered; that the active
executions agree with the completed-only ledger; that every task page carries a
run history; that the published-reference values are recorded where claimed;
that the Run-1 to Run-3 archive and the Run-2 campaign artifacts still match
their recorded hashes; and that the comparison tables and CSV can be rebuilt
from the recorded evidence without drift.

Writes tests/run_traceability_validation.json. Passing shows that the evidence
is linked and reproducible; it is not scientific validation.

Usage: python3 tests/test_run_traceability.py
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENV = os.path.dirname(HERE)
ARCH = "execution_history/before_completed_only_20261112T061830Z"
RUN_DIR = re.compile(r"^Run-[1-9]\d*_\d{4}-\d{2}-\d{2}$")
TASK_IDS = ["%03d" % i for i in range(1, 14)]
results = {"checks": [], "passed": 0, "failed": 0}


def check(name, fn):
    try:
        detail = fn()
        results["checks"].append({"check": name, "status": "PASS", "detail": detail})
        results["passed"] += 1
        print(f"  PASS  {name}: {detail}")
    except Exception as e:  # recorded, never hidden
        results["checks"].append({"check": name, "status": "FAIL", "detail": str(e)[:400]})
        results["failed"] += 1
        print(f"  FAIL  {name}: {str(e)[:400]}")


def path(rel):
    return os.path.normpath(os.path.join(ENV, rel.split("#")[0]))


def exists(rel):
    return os.path.exists(path(rel))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def jread(rel):
    with open(path(rel), encoding="utf-8") as f:
        return json.load(f)


def strings(node):
    """Every string in a nested registry value."""
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from strings(v)
    elif isinstance(node, list):
        for v in node:
            yield from strings(v)


def slug(heading):
    """GitHub-style anchor for one heading line."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s", "-", s)


def anchors(rel):
    out = set()
    with open(path(rel), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                out.add(slug(m.group(1)))
            out.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', line))
    return out


# ==================== 1. registry structure ====================
def check_registry_structure():
    reg = jread("benchmark/run_registry.json")
    for key in ("runs", "executions", "task_records", "published_references"):
        if not reg.get(key):
            raise AssertionError(f"registry section missing or empty: {key}")
    runs = [r["run_id"] for r in reg["runs"]]
    if runs != ["Run-1_2026-11-10", "Run-2_2026-11-12", "Run-3_2026-11-12", "Run-4_2026-11-12"]:
        raise AssertionError(f"unexpected run lineage: {runs}")
    for r in reg["runs"]:
        for key in ("title", "purpose", "config_delta_vs_prior", "what_ran", "status", "drawbacks", "evidence"):
            if not r.get(key):
                raise AssertionError(f"{r['run_id']} has no {key}")
        if r["number"] != 1 and not r["config_delta_vs_prior"]:
            raise AssertionError(f"{r['run_id']} does not state its config delta")
    ids = [e["execution_id"] for e in reg["executions"]]
    if len(ids) != len(set(ids)):
        raise AssertionError("duplicate execution ids")
    known = set(runs)
    for e in reg["executions"]:
        if e["run_id"] not in known:
            raise AssertionError(f"{e['execution_id']} names unknown run {e['run_id']}")
    return (f"{len(runs)} runs, each with a config delta and stated drawbacks; "
            f"{len(ids)} executions with unique ids; {len(reg['task_records'])} task records")


# ==================== 2. execution linkage ====================
def check_execution_links():
    reg = jread("benchmark/run_registry.json")
    task_docs = {t["task_id"] for t in reg["task_records"]}
    broken, linked = [], 0
    for e in reg["executions"]:
        where = e["execution_id"]
        if not e.get("tasks") or any(t not in task_docs for t in e["tasks"]):
            broken.append(f"{where}: tasks {e.get('tasks')}")
        cfg, meta, res = e.get("configuration", {}), e.get("run_metadata", {}), e.get("results", {})
        groups = [("configuration.files", cfg.get("files", [])),
                  ("run_metadata.files", meta.get("files", []) + [x for x in (meta.get("benchmark_record"), meta.get("execution_log")) if x]),
                  ("results.metrics", res.get("metrics", [])),
                  ("scripts", e.get("scripts", []) + ([e["script"]] if e.get("script") else []))]
        for label, items in groups:
            for rel in items:
                if exists(rel):
                    linked += 1
                else:
                    broken.append(f"{where}: {label} -> {rel}")
        if not cfg.get("files"):
            broken.append(f"{where}: no configuration file")
        if not (meta.get("files") or meta.get("benchmark_record")):
            broken.append(f"{where}: no run metadata")
        report = res.get("report")
        if not report or not exists(report):
            broken.append(f"{where}: results.report -> {report}")
        elif (not res.get("metrics") and e.get("kind", "benchmark") == "benchmark"
              and e["publication_status"] not in ("BLOCKED", "INCOMPLETE", "REJECTED")):
            broken.append(f"{where}: no results.metrics")
        definition = cfg.get("definition")
        if definition:
            page, _, anchor = definition.partition("#")
            if not exists(page) or anchor not in anchors(page):
                broken.append(f"{where}: definition anchor -> {definition}")
    if broken:
        raise AssertionError("broken links: " + "; ".join(broken[:6]))
    return (f"{len(reg['executions'])} executions: task, configuration, run metadata, results and "
            f"script links all resolve ({linked} file links, {sum(1 for e in reg['executions'] if e['configuration'].get('definition'))} definition anchors)")


# ==================== 3. no unregistered run directory ====================
def check_run_directories_registered():
    reg = jread("benchmark/run_registry.json")
    refs = {s.split("#")[0].rstrip("/") for s in strings(reg)}
    unregistered, total = [], 0
    for top in ("results", "execution_history"):
        for dp, dn, fn in os.walk(os.path.join(ENV, top)):
            dn[:] = [d for d in dn if not os.path.islink(os.path.join(dp, d))]
            for d in dn:
                if RUN_DIR.match(d):
                    total += 1
                    rel = os.path.relpath(os.path.join(dp, d), ENV).replace(os.sep, "/")
                    if not any(r == rel or r.startswith(rel + "/") for r in refs):
                        unregistered.append(rel)
    if unregistered:
        raise AssertionError(f"run directories absent from the registry: {unregistered[:6]}")
    return f"{total} run directories under results/ and execution_history/ are all registered"


# ==================== 4. agreement with the completed-only ledger ====================
def check_active_agrees_with_ledger():
    reg = jread("benchmark/run_registry.json")
    ledger = jread("benchmark/completed_benchmarks.json")
    active = {e["benchmark_id"]: e for e in reg["executions"] if e["publication_status"] == "ACTIVE_COMPLETED"}
    if set(active) != {r["benchmark_id"] for r in ledger}:
        raise AssertionError(f"active executions {sorted(active)} != ledger {sorted(r['benchmark_id'] for r in ledger)}")
    for r in ledger:
        e = active[r["benchmark_id"]]
        if e["run_id"] != r["run_id"] or e["tasks"] != r["tasks_supported"] or e["title"] != r["title"]:
            raise AssertionError(f"execution {e['execution_id']} disagrees with ledger entry {r['benchmark_id']}")
        if e["results"]["report"] != r["report"]:
            raise AssertionError(f"execution {e['execution_id']} report differs from ledger report")
    return f"{len(active)} active executions match the completed-only ledger (run id, tasks, title, report)"


# ==================== 5. task pages carry a run history ====================
def check_task_pages():
    reg = jread("benchmark/run_registry.json")
    missing, rows = [], 0
    for t in reg["task_records"]:
        tid, page = t["task_id"], t["benchmark_page"]
        if tid not in TASK_IDS or not exists(t["task_doc"]) or not exists(page):
            missing.append(f"{tid}: page or task doc")
            continue
        with open(path(page), encoding="utf-8") as f:
            text = f.read()
        if "## Run history and comparison" not in text:
            missing.append(f"{tid}: no run history section")
            continue
        section = text.split("## Run history and comparison", 1)[1]
        first_table = []
        for line in section.splitlines():
            if line.startswith("|"):
                first_table.append(line)
            elif first_table:
                break
        labels = [re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", row.split("|")[1]).strip() for row in first_table[2:]]
        if labels != ["Run-1", "Run-2", "Run-3", "Run-4"]:
            missing.append(f"{tid}: run table rows are {labels}")
        rows += len(labels)
        for key in ("report", "provenance", "brief"):
            if not exists(t["result_record"][key]):
                missing.append(f"{tid}: result_record.{key}")
        for run in ("run2_benchmark", "run3_benchmark"):
            if not exists(t[run]["report"]) or not t[run]["evidence_status"]:
                missing.append(f"{tid}: {run}")
    if sorted(t["task_id"] for t in reg["task_records"]) != TASK_IDS:
        missing.append("task_records do not cover tasks 001-013")
    if missing:
        raise AssertionError("; ".join(missing[:6]))
    return f"13 task pages each link task definition, result record, Run-2 and Run-3 records and a 4-run table ({rows} rows)"


# ==================== 6. published references are recorded ====================
def check_published_references():
    reg = jread("benchmark/run_registry.json")
    bad = []
    for p in reg["published_references"]:
        for key in ("key", "text", "match", "source", "recorded_in"):
            if not p.get(key):
                bad.append(f"{p.get('key')}: no {key}")
        for rel in p.get("recorded_in", []):
            if not exists(rel):
                bad.append(f"{p['key']}: {rel}")
        if p.get("value") is not None:
            tokens = {f"{p['value']}", f"{p['value']:.3f}"}
            if not any(tok in open(path(rel), encoding="utf-8").read() for rel in p["recorded_in"] for tok in tokens):
                bad.append(f"{p['key']}: value {p['value']} not found in its recorded source")
    matched = sum(1 for p in reg["published_references"] if p.get("match") == "matched")
    if bad:
        raise AssertionError("; ".join(bad[:6]))
    return f"{len(reg['published_references'])} published references resolve to where they are recorded ({matched} matched comparators)"


# ==================== 7. external evidence identity ====================
def check_external_evidence():
    reg = jread("benchmark/run_registry.json")
    present = mismatch = 0
    for e in reg.get("external_evidence", []):
        if os.path.isfile(e["path"]):
            present += 1
            if sha256(e["path"]) != e["sha256"]:
                mismatch += 1
    if mismatch:
        raise AssertionError(f"{mismatch} external evidence file(s) no longer match the recorded SHA-256")
    return (f"{len(reg.get('external_evidence', []))} external records identified by SHA-256; "
            f"{present} present on this machine and matching")


# ==================== 8. archive integrity ====================
def check_archive_integrity():
    a = path(ARCH)
    inv = jread(ARCH + "/archive_inventory.json")
    bad = [r["path"] for r in inv if not os.path.isfile(os.path.join(a, r["path"]))
           or sha256(os.path.join(a, r["path"])) != r["sha256"]]
    if bad:
        raise AssertionError(f"{len(bad)} archived file(s) missing or changed, e.g. {bad[:3]}")
    return f"{len(inv)} archived files match the archive inventory SHA-256"


def check_campaign_provenance():
    """Run-2 campaign provenance: every artifact resolves directly or through the archive root."""
    rel = ARCH + "/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/PROVENANCE.json"
    manifest = jread(rel)
    direct = archived = 0
    bad = []
    for r in manifest:
        p = path(r["destination"])
        if not os.path.isfile(p) and os.path.isfile(os.path.join(path(ARCH), r["destination"])):
            p = os.path.join(path(ARCH), r["destination"])
            archived += 1
        else:
            direct += 1
        if not os.path.isfile(p) or sha256(p) != r["sha256"]:
            bad.append(r["destination"])
    if bad:
        raise AssertionError(f"{len(bad)} campaign artifact(s) missing or changed, e.g. {bad[:3]}")
    return f"{len(manifest)} Run-2 campaign artifacts match their recorded SHA-256 ({direct} in place, {archived} via the archive root)"


# ==================== 9. comparison data ====================
def load_comparison():
    with open(path("benchmark/run_comparison.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_comparison_rows():
    rows = load_comparison()
    seen, bad = set(), []
    for r in rows:
        if not os.path.isfile(path(r["source"])):
            bad.append(r["source"])
        if r["derivation"] and "median" not in r["derivation"] and "mean of" not in r["derivation"] and "RS3 minus" not in r["derivation"]:
            bad.append("undeclared derivation: " + r["derivation"])
        key = tuple(r[c] for c in ("run", "benchmark", "model", "cohort", "endpoint", "metric", "k", "panel", "ci_method"))
        if key in seen:
            bad.append("duplicate row: " + " ".join(key[:5]))
        seen.add(key)
        for c in ("value", "ci_low", "ci_high"):
            if r[c] and not re.fullmatch(r"-?\d+(\.\d+)?(e-?\d+)?", r[c]):
                bad.append(f"non-numeric {c}: {r[c]}")
    if bad:
        raise AssertionError("; ".join(bad[:5]))
    by_run = {}
    for r in rows:
        by_run[r["run"].split("_")[0]] = by_run.get(r["run"].split("_")[0], 0) + 1
    sources = len({r["source"] for r in rows})
    return f"{len(rows)} measurements, unique keys, every row naming an existing recorded file ({sources} files); per run {by_run}"


def check_run4_reproduces_prior_runs():
    rows = load_comparison()
    key = lambda r: (r["benchmark"], r["model"], r["cohort"], r["endpoint"], r["metric"])
    model_bench = ("cas9", "be_hive", "pe_pridict2", "pe_deepprime")
    r3 = {key(r): r for r in rows if r["run"] == "Run-3_2026-11-12" and r["metric"] == "spearman" and r["benchmark"] in model_bench}
    r4 = [r for r in rows if r["run"] == "Run-4_2026-11-12" and r["metric"] == "spearman" and r["benchmark"] in model_bench]
    if len(r4) != 18 or len(r3) != 18:
        raise AssertionError(f"expected 18 correlation rows in Run-3 and Run-4, found {len(r3)} and {len(r4)}")
    for r in r4:
        o = r3.get(key(r))
        if o is None or any(o[c] != r[c] for c in ("n", "value", "ci_low", "ci_high")):
            raise AssertionError(f"Run-4 differs from Run-3: {key(r)}")
    return "all 18 Run-4 correlations equal the Run-3 rows exactly (n, value and both interval bounds)"


def check_tables_rebuild():
    out = subprocess.run([sys.executable, "-I", os.path.join(ENV, "scripts/benchmarks/build_run_comparison.py"), "--check"],
                         capture_output=True, text=True, timeout=300, cwd=ENV)
    if out.returncode != 0:
        raise AssertionError((out.stdout + out.stderr).strip()[-350:])
    m = re.search(r"(\d+) measurements from (\d+) recorded files; (\d+) table blocks; (\d+) block placements", out.stdout)
    return f"comparison CSV and {m.group(3)} table blocks rebuild identically from {m.group(2)} recorded files ({m.group(4)} placements)"


# ==================== 10. document links and anchors ====================
def check_document_links():
    docs, broken, n = [], [], 0
    for dp, dn, fn in os.walk(path("benchmark")):
        docs += [os.path.join(dp, f) for f in fn if f.endswith(".md")]
    docs.append(path("results/HISTORY.md"))
    for doc in docs:
        base = os.path.dirname(doc)
        with open(doc, encoding="utf-8") as f:
            text = f.read()
        for target in re.findall(r"\]\(([^)\s]+?)\)", text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            resolved = os.path.normpath(os.path.join(base, file_part)) if file_part else doc
            n += 1
            if not os.path.exists(resolved):
                broken.append(f"{os.path.relpath(doc, ENV)} -> {target}")
            elif anchor and resolved.endswith(".md") and anchor not in anchors(resolved):
                broken.append(f"{os.path.relpath(doc, ENV)} -> {target} (no such heading)")
    if broken:
        raise AssertionError("; ".join(broken[:5]))
    return f"{n} links in benchmark pages and the history note resolve, including heading anchors"


if __name__ == "__main__":
    print(f"Testing run traceability for CRISPR-Design at {ENV}")
    for name, fn in [
        ("registry_structure", check_registry_structure),
        ("execution_links", check_execution_links),
        ("run_directories_registered", check_run_directories_registered),
        ("active_agrees_with_ledger", check_active_agrees_with_ledger),
        ("task_pages", check_task_pages),
        ("published_references", check_published_references),
        ("external_evidence", check_external_evidence),
        ("archive_integrity", check_archive_integrity),
        ("campaign_provenance", check_campaign_provenance),
        ("comparison_rows", check_comparison_rows),
        ("run4_reproduces_prior_runs", check_run4_reproduces_prior_runs),
        ("tables_rebuild", check_tables_rebuild),
        ("document_links", check_document_links),
    ]:
        check(name, fn)
    with open(os.path.join(HERE, "run_traceability_validation.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\n{results['passed']} passed, {results['failed']} failed -> tests/run_traceability_validation.json")
    sys.exit(1 if results["failed"] else 0)
