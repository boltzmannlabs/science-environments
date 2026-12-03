import json, subprocess, hashlib, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# 1) validate manual gate (deps completed)
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
gate = json.load(open(ROOT/"inputs/md_shortlist.json"))
ev = {"outcome":"success",
 "summary": f"MD shortlist gate frozen before outcome inspection: rule pre-registered (REF+MUT1+5 static-composite-selected candidates); gates checked on completed evidence - EP-ACC-05 severe clashes 0 and EP-SEQ-01 framework edits 0 on all arms -> no exclusions; 7 arms selected: {gate['selected_arms']}.",
 "artifacts":[{"path":"inputs/md_shortlist.json","sha256":sha("inputs/md_shortlist.json")}],
 "endpoints":[]}
(ROOT/"execution/e-md-shortlist-gate_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-md-shortlist-gate", "--evidence", str(ROOT/"execution/e-md-shortlist-gate_evidence.json"))
print("gate:", rc, out[:200])

# 2) tc04 placeholder output -> replace with versioned file outputs (md_run_log + inventory)
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc04-md'").fetchone()[0]); db.close()
spec["id"] = "e-tc04-md-v2"
spec["outputs"] = [{"path":"raw/tc04/md_run_log.json"}, {"path":"raw/tc04/md_inventory.json"}]
spec["version"] = "s08_md.py (frozen run_001/run_003 driver family; HMR 2fs; shared GPU lock E75 requeue) + inventory writer"
(ROOT/"execution/e-tc04-md-v2.json").write_text(json.dumps(spec, indent=1))
t = (ROOT/"code/s08_md.py").read_text()
if "md_inventory.json" not in t:
    t = t.replace('''    json.dump(log, open(log_path,"w"), indent=1)
    print("wrote md_run_log.json")''',
'''    json.dump(log, open(log_path,"w"), indent=1)
    import glob as _g, hashlib as _h
    npzs = sorted(_g.glob(os.path.join(MD, "*_s*.npz")))
    inv = {"n_replicas": len(npzs), "files": {os.path.basename(f): _h.sha256(open(f,"rb").read()).hexdigest() for f in npzs}, "expected": len(ARMS)*3}
    json.dump(inv, open(os.path.join(MD, "md_inventory.json"), "w"), indent=1)
    print("wrote md_run_log.json")''')
    (ROOT/"code/s08_md.py").write_text(t)
import ast; ast.parse(t); print("s08 + inventory writer")
rc, out = run("replace-stage", "--stage", "e-tc04-md", "--file", str(ROOT/"execution/e-tc04-md-v2.json"), "--reason", "Diagnosis: placeholder per-replica output pattern unverifiable by file-only checks (pre-launch declaration fix; no attempt has run yet). Same frozen protocol/dependencies/endpoints; slot outputs now md_run_log.json + md_inventory.json.")
print("replace tc04:", rc, out[:200])
# 3) launch MD (long: ~4h GPU bounded under lock)
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "4096", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:400])