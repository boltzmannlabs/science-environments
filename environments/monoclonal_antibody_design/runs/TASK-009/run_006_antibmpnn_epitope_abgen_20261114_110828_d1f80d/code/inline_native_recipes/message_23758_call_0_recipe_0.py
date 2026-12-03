import csv, hashlib, json, re, subprocess
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
SRC = B / "src/task_009_trem2_scfv_design/run_002_epitope_abgen"
RES = B / "results/task_009_trem2_scfv_design/run_002_epitope_abgen"

# ---- 1) submission_record.md prose truths ----
sp = SRC / "inputs/submission_record.md"
t = sp.read_text()
old_status = 'Status: submitted, polling (diagnosis 2026-11-16 ~12:05 UTC — see ../ISSUE_DIAGNOSIS.md; live check: both docs 404 "No Output Found" = queued/no output record yet, poller active)'
new_status = ('Status: submitted, outcome_unknown (2026-11-16 — see ../ISSUE_DIAGNOSIS.md; latest observation 2026-11-16T20:38:38Z: both docs 404 "No Output Found", '
              'which is an unknown-outcome state, NOT evidence of queuing or of a missing/failing job)')
assert old_status in t; t = t.replace(old_status, new_status)

old_mon = """Background poller `code/poll_epitope_abgen.py` (PID recorded in logs/poller.log): GET nodeapis.boltzmann.co/api/result every 5 min per doc, 20 h cap; auto-downloads and extracts output archive to `outputs/` on completion; logs terminal-failure bodies to `logs/`."""
new_mon = ("""Polling-only reader v2 `code/poll_epitope_abgen_v2.py` (PID 2248314, launched 2026-11-16T19:02:38Z): GET nodeapis.boltzmann.co/api/result
every 5 min per doc under the original 20 h window ending 2026-11-17T07:03:33Z; auto-downloads and extracts output archive to `outputs/` on a terminal state; unbuffered log at
`inputs/execution_records/polling_logs/poller_v2.log`. The original reader `code/poll_epitope_abgen.py` (PID 1063972, logs moved to `inputs/history/poller.log`, `poller_stdout.log`)
was retired 2026-11-16 ~19:03Z after a verified one-cycle-overlap handoff (same doc IDs, same canonical requests, no monitoring gap). Receipt history below is unchanged.""")
assert old_mon in t; t = t.replace(old_mon, new_mon)

old_oc = """Generated CDR-backbone PDB structures + generation report (per tool contract). Sequence design is a separate downstream step (AntiBMPNN), not part of this run."""
new_oc = ("""Backbone-only contract for THIS run: generated CDR-backbone PDB structures + generation report (per tool contract). No sequence design happens here.

Scope note (2026-11-16): run_003_agcdr_backbone (agcdr_diff backbone redirection + local AntiBMPNN) is a SEPARATE COMPLETED alternative lane — it was not derived from, and does not consume,
these unavailable epitope_abgen outputs. Epitope-conditioned downstream work required by the original selected workflow still needs actual epitope output and its original gates; the alternate
branch is not a substitute for completion of this branch.""")
assert old_oc in t; t = t.replace(old_oc, new_oc)
sp.write_text(t)
print("submission_record.md updated")

# ---- 2) run.json antigen sha transcription fix (actual bytes prove 3b43 correct) ----
rj_p = RES / "run.json"
rj = rj_p.read_text()
assert "0f036755cc61960b95af667c8303fb08d48e9ff8cc393c43e96e3b2260f60760" in rj
rj = rj.replace("0f036755cc61960b95af667c8303fb08d48e9ff8cc393c43e96e3b2260f60760",
                "0f036755cc61960b95af667c8303fb08d48e9ff8cc393b43e96e3b2260f60760")
rj_p.write_text(rj)
print("run.json antigen sha corrected (3c43 -> 3b43, verified vs actual input bytes)")

# ---- 3) re-pin yaml scientific hash + refresh inventory LAST ----
yml = SRC / "run.yaml"
txt = yml.read_text()
sha_run = hashlib.sha256(rj_p.read_bytes()).hexdigest()
txt = re.sub(r"sha256: [0-9a-f]{64}(?=\n\s+agent_settings)", "sha256: " + sha_run, txt, count=1)
yml.write_text(txt)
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
print("inventory refreshed; yaml re-pinned", sha_run[:12])

# ---- 4) unmodified audit ----
r = subprocess.run(["/home/boltzmann10/anaconda3/bin/python",
                    "/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/audit_task9.py"],
                   capture_output=True, text=True, cwd=str(B))
fails = [json.loads(ln) for ln in r.stdout.splitlines() if ln.strip().startswith("{") and '"passed": false' in ln]
print("audit fails:", len(fails))
for fd in fails: print(json.dumps(fd)[:300])
