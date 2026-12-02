import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
spec = json.load(open(ROOT/"execution/e-tc01-predict-v2.json"))
spec["outputs"] = [{"path":"raw/tc01/tc01_all_arms_summary.json"}]   # single slot, matching original count
spec["kind"] = "manual"
spec["version"] = spec.get("version","") + " | MAIN-executed native jobs; manual-kind registration (arm-job map + per-arm analyses in evidence)"
(ROOT/"execution/e-tc01-predict-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-tc01-predict", "--file", str(ROOT/"execution/e-tc01-predict-v2.json"), "--reason", "Same science: 7 arms x 5 AFM models, E1-retention verified, off-E1 modes flagged, arm-job map preserved (all jobs terminal Success). MAIN executed the native Multimer jobs itself; manual-kind registration of verified outputs per ledger contract. Single slot = consolidated summary; model agreement + per-arm analyses carried as evidence artifacts.")
print("replace:", rc, out[:200])
ev = json.loads((ROOT/"execution/e-tc01-predict-v2_evidence.json").read_text())
(ROOT/"execution/e-tc01-predict-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc01-predict-v2", "--evidence", str(ROOT/"execution/e-tc01-predict-v2_evidence.json"))
print("validate:", rc, out[:250])