import csv, hashlib, json, re, subprocess
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
SRC = B / "src/task_009_trem2_scfv_design/run_002_epitope_abgen"
LOG = SRC / "inputs/execution_records/polling_logs/poller_v2.log"
last = [l for l in LOG.read_text().splitlines() if l.strip()][-1]
stamp = last.split()[1]
print("latest reader observation:", stamp)

dp = SRC / "ISSUE_DIAGNOSIS.md"
d = dp.read_text()

# 1) intro
old = """Answer: three distinct failure layers, two already fixed on our side, one
server-side. Evidence below is from boltzmann_status terminal records,
upload receipts, and session logs."""
new = """Answer, stated as three distinct evidence layers (historical facts separated
from current unknowns): (1) two HISTORICAL input-validation failures caused by
our payload formatting — fixed locally, and the corrected payloads were
ACCEPTED; (2) one HISTORICAL generator-subprocess failure (exit 2), exact
cause unconfirmed; (3) the CURRENT accepted Nov-16 submissions have UNKNOWN
execution outcomes — acceptance is not evidence that hosted runtime
validation or execution ever proceeded. Evidence below is from
boltzmann_status terminal records, upload receipts, and session logs."""
assert old in d; d = d.replace(old, new)

# 2) Layer 1 heading + closing paragraph
old = "## Layer 1 — OUR payload format errors (FIXED, proven by acceptance)"
new = "## Layer 1 — HISTORICAL: our payload format errors rejected at input validation (formatting fixed locally; corrected payloads accepted)"
assert old in d; d = d.replace(old, new)
old = """Both jobs died in ~5 s at main.py input validation (tracebacks in session
20261114_110401_625a94). The Nov 16 submissions pass this layer."""
new = """Both jobs died in ~5 s at main.py input validation (tracebacks in session
20261114_110401_625a94). The Nov 16 submissions use the corrected payload
format and were ACCEPTED; acceptance proves only schema/format validity at
submission time — no hosted runtime-validation frontier beyond acceptance is
known for them."""
assert old in d; d = d.replace(old, new)

# 3) Layer 2 heading
old = "## Layer 2 — SERVER runtime crash in the AbsciDiff generator (real blocker)"
new = "## Layer 2 — HISTORICAL: generator-subprocess failure (exit 2), exact cause unconfirmed"
assert old in d; d = d.replace(old, new)

# 4) Layer 3 absolute wording
old = """5 of 8 submissions never reach ANY terminal state: doc registered, uploads
'uploaded', submission 'accepted', then /api/result returns 404
"No Output Found" forever:"""
new = """5 of 8 submissions have had no terminal state observed during the saved
polling windows: doc registered, uploads 'uploaded', submission 'accepted',
then /api/result returns 404 "No Output Found" on every poll observed so far:"""
assert old in d; d = d.replace(old, new)

# 5) current submissions heading
old = "## Current live submissions (canonical, correct payload)"
new = "## Current accepted, unresolved submissions (execution outcome unknown; canonical vs typo-control)"
assert old in d; d = d.replace(old, new)

# 6) bottom polling pointer
old = """frame (min H-A CA distance 3.96 A, H104-A90). Background poller
code/poll_epitope_abgen.py (5-min interval, 20-h cap) auto-downloads the
output archive to outputs/ when it appears."""
new = f"""frame (min H-A CA distance 3.96 A, H104-A90). Polling-only reader v2
code/poll_epitope_abgen_v2.py (PID 2248314, launched 2026-11-16T19:02:38Z;
unbuffered log inputs/execution_records/polling_logs/poller_v2.log) polls both
doc IDs every 5 min under the original 20-h window ending 2026-11-17T07:03:33Z
and auto-downloads the output archive to outputs/ if one appears; latest
actual observation {stamp}Z: both docs 404 outcome_unknown."""
assert old in d; d = d.replace(old, new)

# 7) decision rule: run_003 explicitly separate, not completion
old = """  execution-outcome-unknown for this period, keep the doc IDs open for later
  opportunistic checks, and rely on the completed same-operation alternative
  (agcdr_diff backbone redirection + AntiBMPNN, run_003 — already completed;
  do not repeat it). A definitive terminal answer needs server-side"""
new = """  execution-outcome-unknown for this period, keep the doc IDs open for later
  opportunistic checks, and continue reporting against the completed
  SEPARATE alternative lane (agcdr_diff backbone redirection + AntiBMPNN,
  run_003 — an independent branch, already completed; do not repeat it).
  run_003 does NOT complete or substitute for this unresolved epitope
  branch; epitope-conditioned downstream stages still require actual
  epitope_abgen output and their original gates. A definitive terminal
  answer needs server-side"""
assert old in d; d = d.replace(old, new)

dp.write_text(d)

# verify contradictions removed
bad = ["never reach ANY terminal", "404\n\"No Output Found\" forever", "FIXED, proven by acceptance",
       "The Nov 16 submissions pass this layer", "two already fixed on our side, one",
       "## Current live submissions", "code/poll_epitope_abgen.py (5-min interval"]
leftover = [b for b in bad if b in d]
print("contradiction check leftover:", leftover or "NONE")

# inventory refresh for this file + audit
INV = SRC / "inputs/execution_records/run_files.csv"
rows = list(csv.DictReader(open(INV))); cols = list(rows[0].keys())
def resolv(v):
    v = v.strip().split("#")[0]
    if v.startswith("@src/"): return SRC / v[5:]
    if v.startswith("@results/"): return B / "results" / v[9:]
    p = Path(v)
    if p.is_absolute(): return p
    if v.startswith(("src/", "results/", "configs/", "benchmark/")): return B / p
    return SRC / p
for r_ in rows:
    t_ = resolv(r_["path"])
    if t_ is not None and t_.is_file():
        if "poller_v2" in t_.name:
            r_["bytes"] = ""; r_["sha256"] = ""; r_["mutable"] = "live poller log; unpinned by design"
        else:
            r_["bytes"] = str(t_.stat().st_size); r_["sha256"] = hashlib.sha256(t_.read_bytes()).hexdigest()
with open(INV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("inventory refreshed")

r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python",
                    "/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/audit_task9.py"],
                   capture_output=True, text=True, cwd=str(B))
fails = [json.loads(ln) for ln in r.stdout.splitlines() if ln.strip().startswith("{") and '"passed": false' in ln]
print("audit fails:", len(fails))
for fd in fails: print(json.dumps(fd)[:300])
