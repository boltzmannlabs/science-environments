import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

rc, out = run("block", "--stage", "e-s1-control-v3", "--reason", "Remote-kind replacement cannot receive the existing job receipt (job 6b045803e20bc548f6f4f2d7 is bound to its superseded predecessor e-s1-control-v2 by ledger design; transferring receipts is forbidden and no duplicate submission is permitted for a scientifically identical job). MAIN executed the native Multimer_Structure_Prediction job itself; per the ledger contract a manual-kind stage registers MAIN-executed verified outputs.")
print("block v3:", rc, out[:150])
new = json.loads((ROOT/"execution/e-s1-control-v3.json").read_text())
new["id"] = "e-s1-control-v4"; new["kind"] = "manual"
new["version"] = "Multimer_Structure_Prediction job 6b045803e20bc548f6f4f2d7 (MAIN-executed native tool; manual-kind registration of verified outputs)"
new["outputs"] = [{"path": "raw/tc01/s1_receipt_v3.json"}]
(ROOT/"execution/e-s1-control-v4.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "e-s1-control-v3", "--file", str(ROOT/"execution/e-s1-control-v4.json"), "--reason", "Diagnosis: remote-kind stage cannot inherit the job receipt bound to its superseded predecessor; no duplicate submission allowed. Compatibility: same job evidence, same pass rule, same endpoints/dependencies; kind changed to manual to register MAIN-executed verified outputs per ledger contract; single slot output = receipt file (analysis JSON + input + void record carried as evidence artifacts).")
print("replace v4:", rc, out[:250])
rc, out = run("validate", "--stage", "e-s1-control-v4", "--evidence", str(ROOT/"execution/e-s1-control-v3_evidence.json"))
print("validate v4:", rc, out[:300])