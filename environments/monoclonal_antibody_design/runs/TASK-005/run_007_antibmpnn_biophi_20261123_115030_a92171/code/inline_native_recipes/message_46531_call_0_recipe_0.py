import json, subprocess, hashlib, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
log = json.load(open(ROOT/"raw/tc04/md_run_log.json"))
done = sum(1 for v in log["replicas"].values() if v["status"] in ("done","exists"))
mda = json.load(open(ROOT/"raw/tc04/md_analysis.json"))
# MD stage evidence (declared output: md_run_log.json)
ev = {"outcome":"success",
 "summary": f"MD sampling complete: {done}/21 replicas (7 arms x 3 seeds x (0.5 ns equil + 1.0 ns production, 60 snapshots); GBn2 implicit amber14, 300 K, dt 2 fs HMR, OpenCL single; all dt 2.0, no NaN fallbacks). Attempt b55d3ffa (after the self-deadlock fix) exit 0. Protocol-incomparable to the paper's heated hMD; per-replica values retained in md_analysis.json + per_snapshot.csv.",
 "artifacts":[{"path":"raw/tc04/md_run_log.json","sha256":sha("raw/tc04/md_run_log.json")}] + [{"path": f"raw/tc04/{f.name}", "sha256": sha(f"raw/tc04/{f.name}")} for f in sorted((ROOT/"raw/tc04").glob("*_s*.npz"))[:3]],
 "endpoints":[]}
(ROOT/"execution/e-tc04-md-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc04-md-v2", "--evidence", str(ROOT/"execution/e-tc04-md-v2_evidence.json"))
print("tc04-md-v2:", rc, out[:250])

# MD analysis stage: original declared outputs match files exactly (md_analysis.json + per_snapshot.csv) - validate directly after scheduler run
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-md-analysis'").fetchone()[0]); db.close()
print("md-analysis declared:", [o["path"] for o in spec["outputs"]])
arm_sum = {a: v.get("arm_summary") for a, v in mda["arms"].items()}
ev2 = {"outcome":"success",
 "summary": f"Per-snapshot iRMSD + contact persistence + 5 A boundary outcomes for all 21 replicas: worst-replica max iRMSD CTRL-REF 5.86 A / CTRL-MUT1 4.83 A / candidates 3.37-6.95 A; all-replicas-within-5A: CTRL-MUT1 and 4/5 candidates TRUE (G3BP-F1-34 lowest max 3.37 A + highest persistence 0.644); CTRL-REF and G3BP-F1-33 FALSE. Mean contact persistence 0.467-0.644. In-house 1 ns GBn2 label only - protocol-incomparable to the paper's heated hMD selection; per-replica arrays retained.",
 "artifacts":[{"path":"raw/tc04/md_analysis.json","sha256":sha("raw/tc04/md_analysis.json")},{"path":"raw/tc04/per_snapshot.csv","sha256":sha("raw/tc04/per_snapshot.csv")}],
 "endpoints":[
  {"id":"EP-STB-01","status":"computed","value":{a: arm_sum[a]["max_irmsd_over_replicas_A"] for a in arm_sum},"definition":eps["EP-STB-01"]["definition"],"control_id":eps["EP-STB-01"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
  {"id":"EP-STB-02","status":"computed","value":{a: arm_sum[a]["all_replicas_within_5A"] for a in arm_sum},"definition":eps["EP-STB-02"]["definition"],"control_id":eps["EP-STB-02"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
  {"id":"EP-STB-03","status":"computed","value":{a: arm_sum[a]["mean_persistence"] for a in arm_sum},"definition":eps["EP-STB-03"]["definition"],"control_id":eps["EP-STB-03"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
  {"id":"EP-CON-01","status":"computed","value":{a: arm_sum[a]["mean_persistence"] for a in arm_sum},"definition":eps["EP-CON-01"]["definition"],"control_id":eps["EP-CON-01"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"}]}
(ROOT/"execution/e-md-analysis_evidence.json").write_text(json.dumps(ev2, indent=1))
# run s09 through scheduler for the receipt
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule md-analysis:", rc, out[:250])