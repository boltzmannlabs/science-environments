import csv, hashlib, json, re, subprocess
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
SRC = B / "src/task_009_trem2_scfv_design/run_002_epitope_abgen"
RES = B / "results/task_009_trem2_scfv_design/run_002_epitope_abgen"

# 1) report.md: v2 reader -> v3 reader
rp = RES / "report.md"
t = rp.read_text()
t = t.replace(
    "Polling-only reader v2 (PID 2248314, launched 2026-11-16T19:02:38Z, unbuffered log at\nsrc/inputs/execution_records/polling_logs/poller_v2.log)",
    "Polling-only reader v3 (PID 2530908, launched 2026-11-16T21:13:12Z, CPU-only, no GPU lock; unbuffered log at\nsrc/inputs/execution_records/polling_logs/poller_v3.log)")
t = t.replace("The original reader PID 1063972 was retired 2026-11-16 ~19:03Z after a verified one-cycle-overlap handoff (same doc IDs, same canonical GET requests, no monitoring gap).",
              "Reader lineage: PID 1063972 (original) retired ~19:03Z; PID 2248314 (v2) retired 2026-11-16 ~21:13Z — each via verified one-cycle-overlap handoff (same doc IDs, same canonical GET requests, no monitoring gap).")
t = re.sub(r"latest observation 2026-11-16T\d\d:\d\d:\d\dZ: both docs still", "latest observation 2026-11-16T21:13:17Z: both docs still", t)
t = re.sub(r"latest check 2026-11-16T\d\d:\d\d:\d\dZ", "latest check 2026-11-16T21:13:17Z", t)
rp.write_text(t)

# 2) ISSUE_DIAGNOSIS.md polling pointer
dp = SRC / "ISSUE_DIAGNOSIS.md"
d = dp.read_text()
d = d.replace(
    """Polling-only reader v2
code/poll_epitope_abgen_v2.py (PID 2248314, launched 2026-11-16T19:02:38Z;
unbuffered log inputs/execution_records/polling_logs/poller_v2.log) polls both
doc IDs every 5 min under the original 20-h window ending 2026-11-17T07:03:33Z
and auto-downloads the output archive to outputs/ if one appears; latest
actual observation 20:43:40Z: both docs 404 outcome_unknown.""",
    """Polling-only reader v3
code/poll_epitope_abgen_v3.py (PID 2530908, launched 2026-11-16T21:13:12Z; CPU-only, holds no GPU lock;
unbuffered log inputs/execution_records/polling_logs/poller_v3.log) polls both doc IDs every 5 min under
the original 20-h window ending 2026-11-17T07:03:33Z and auto-downloads the output archive to outputs/ if
one appears; latest actual observation 21:13:17Z: both docs 404 outcome_unknown. Reader lineage: PID 1063972
(original) -> PID 2248314 (v2) -> PID 2530908 (v3); all handoffs one-cycle-overlap, no monitoring gap.
Registered watchdog handle: codex_chat_monitor_20261116/task9_1_reader.json.""")
dp.write_text(d)

# 3) submission_record.md monitoring section
sp = SRC / "inputs/submission_record.md"
s = sp.read_text()
s = s.replace(
    """Polling-only reader v2 `code/poll_epitope_abgen_v2.py` (PID 2248314, launched 2026-11-16T19:02:38Z): GET nodeapis.boltzmann.co/api/result
every 5 min per doc under the original 20 h window ending 2026-11-17T07:03:33Z; auto-downloads and extracts output archive to `outputs/` on a terminal state; unbuffered log at
`inputs/execution_records/polling_logs/poller_v2.log`. The original reader `code/poll_epitope_abgen.py` (PID 1063972, logs moved to `inputs/history/poller.log`, `poller_stdout.log`)
was retired 2026-11-16 ~19:03Z after a verified one-cycle-overlap handoff (same doc IDs, same canonical requests, no monitoring gap). Receipt history below is unchanged.""",
    """Polling-only reader v3 `code/poll_epitope_abgen_v3.py` (PID 2530908, launched 2026-11-16T21:13:12Z; CPU-only, holds no GPU lock): GET nodeapis.boltzmann.co/api/result
every 5 min per doc under the original 20 h window ending 2026-11-17T07:03:33Z; auto-downloads and extracts output archive to `outputs/` on a terminal state; unbuffered log at
`inputs/execution_records/polling_logs/poller_v3.log`. Reader lineage: original PID 1063972 (logs at `inputs/history/poller.log`, `poller_stdout.log`) retired ~19:03Z; v2 PID 2248314
(log `polling_logs/poller_v2.log`, preserved) retired ~21:13Z — each via verified one-cycle-overlap handoff with no monitoring gap. Receipt history below is unchanged.""")
sp.write_text(s)

# 4) observable event + tool_details C02 refresh
ev = SRC / "inputs/execution_records/observable_events.jsonl"
ev.write_text(ev.read_text() + json.dumps({
    "ts": "2026-11-16T21:13:30Z",
    "event": "reader handoff v2->v3: new CPU-only reader PID 2530908 (no GPU lock; v2 wrongly held a shared flock on local_gpu.lock) registered at task9_1_reader.json, fresh authenticated 404 outcome_unknown observations of both doc IDs logged 21:13:16/17Z BEFORE v2 PID 2248314 was stopped; one-cycle overlap, no gap; v2 logs preserved",
}) + "\n")

td = SRC / "inputs/execution_records/tool_details.json"
T = json.loads(td.read_text())
if "C02" in T:
    T["C02"] = {
        "tool": "poll_epitope_abgen_v3.py (local, CPU-only)",
        "purpose": "polling-only reader; no GPU lock (v2 held a shared flock that blocked exclusive GPU holders)",
        "pid": 2530908,
        "interval": "5 min",
        "cap": "20 h from ORIGINAL poller start 2026-11-16T11:03:33Z (ends 2026-11-17T07:03:33Z)",
        "log": "inputs/execution_records/polling_logs/poller_v3.log (unbuffered)",
        "watchdog_handle": "/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/task9_1_reader.json",
        "lineage": "PID 1063972 (original) -> PID 2248314 (v2, logs preserved) -> PID 2530908 (v3); all handoffs verified no-gap",
    }
td.write_text(json.dumps(T, indent=1))

# 5) refresh inventory + audit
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
# add v3 entries if missing
paths = {r_["path"].strip() for r_ in rows}
for extra in ("code/poll_epitope_abgen_v3.py", "inputs/execution_records/polling_logs/poller_v3.log"):
    if extra not in paths:
        row = {c: "" for c in cols}; row["path"] = extra
        rows.append(row)
for r_ in rows:
    t_ = resolv(r_["path"])
    if t_ is not None and t_.is_file():
        if "poller_v3" in t_.name:
            r_["bytes"] = ""; r_["sha256"] = ""; r_["mutable"] = "live poller log; unpinned by design"
        else:
            r_["bytes"] = str(t_.stat().st_size); r_["sha256"] = hashlib.sha256(t_.read_bytes()).hexdigest()
with open(INV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python",
                    "/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/audit_task9.py"],
                   capture_output=True, text=True, cwd=str(B))
fails = [json.loads(ln) for ln in r.stdout.splitlines() if ln.strip().startswith("{") and '"passed": false' in ln]
print("audit fails:", len(fails))
for fd in fails: print(json.dumps(fd)[:240])
