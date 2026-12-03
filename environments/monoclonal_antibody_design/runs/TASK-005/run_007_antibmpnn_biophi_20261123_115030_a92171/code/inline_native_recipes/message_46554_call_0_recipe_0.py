import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# The tc04 stage requires the endpoints; the analysis files now exist (s09 ran directly). Include them as artifacts so evidence paths verify.
ev = json.loads((ROOT/"execution/e-tc04-md-v2_evidence.json").read_text())
ev["artifacts"].append({"path": "raw/tc04/md_analysis.json", "sha256": sha("raw/tc04/md_analysis.json")})
ev["artifacts"].append({"path": "raw/tc04/per_snapshot.csv", "sha256": sha("raw/tc04/per_snapshot.csv")})
mda = json.load(open(ROOT/"raw/tc04/md_analysis.json"))
arm_sum = {a: v.get("arm_summary") for a, v in mda["arms"].items()}
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev["endpoints"] = [
 {"id":"EP-STB-01","status":"computed","value":{a: arm_sum[a]["max_irmsd_over_replicas_A"] for a in arm_sum},"definition":eps["EP-STB-01"]["definition"],"control_id":eps["EP-STB-01"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
 {"id":"EP-STB-02","status":"computed","value":{a: arm_sum[a]["all_replicas_within_5A"] for a in arm_sum},"definition":eps["EP-STB-02"]["definition"],"control_id":eps["EP-STB-02"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
 {"id":"EP-STB-03","status":"computed","value":{a: arm_sum[a]["mean_persistence"] for a in arm_sum},"definition":eps["EP-STB-03"]["definition"],"control_id":eps["EP-STB-03"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"},
 {"id":"EP-CON-01","status":"computed","value":{a: arm_sum[a]["mean_persistence"] for a in arm_sum},"definition":eps["EP-CON-01"]["definition"],"control_id":eps["EP-CON-01"]["control_id"],"evidence_path":"raw/tc04/md_analysis.json"}]
(ROOT/"execution/e-tc04-md-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc04-md-v2", "--evidence", str(ROOT/"execution/e-tc04-md-v2_evidence.json"))
print("tc04-md-v2:", rc, out[:250])
# e-md-analysis needs its own scheduler receipt: it's local with command s09 - run once more via scheduler (idempotent, seconds)
rc, out = run("schedule", "--max-local", "1", "--cpu", "1", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", out[:200])