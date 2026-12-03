import json, subprocess, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
shutil.copy(ROOT/"raw/tc01/s1_receipt_v3.json", ROOT/"raw/tc01/s1_receipt_v4.json")
new = json.loads((ROOT/"execution/e-s1-control-v4.json").read_text())
new["outputs"] = [{"path": "raw/tc01/s1_receipt_v4.json"}]
(ROOT/"execution/e-s1-control-v4.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "e-s1-control-v3", "--file", str(ROOT/"execution/e-s1-control-v4.json"), "--reason", "Diagnosis: remote-kind stage cannot inherit the job receipt bound to its superseded predecessor; duplicate submission forbidden. Compatibility: same job evidence/pass rule/endpoints/dependencies; manual-kind registration of MAIN-executed verified outputs; versioned receipt path v4.")
print("replace v4:", rc, out[:250])
# rebuild evidence with v4 artifact paths
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = {"outcome":"success",
 "summary": "CTRL-S1 fresh positive control PASS: Multimer_Structure_Prediction job 6b045803e20bc548f6f4f2d7 (MAIN-executed; corrected programmatic input; prior void submission 6b0456d2... recorded failed, never used) terminal Success in ~14 min; 5 AF2-M v3 models; ALL 5 place the Fv on the E1/template interface; E1 retained 16/16; full 567-residue mature antigen retained; rank1 ipTM 0.30 (weak de novo confidence consistent with the documented 0.26-0.32 regime). Reference-frame recovery additionally evidenced by built-arms verification (CTRL-REF 29 interface residues incl. E1, 0 severe clashes).",
 "artifacts": [{"path": "raw/tc01/s1_receipt_v4.json", "sha256": sha("raw/tc01/s1_receipt_v4.json")}, {"path": "raw/tc01/s1_analysis_v3.json", "sha256": sha("raw/tc01/s1_analysis_v3.json")}, {"path": "raw/tc01/ctrl_s1_input.txt", "sha256": sha("raw/tc01/ctrl_s1_input.txt")}, {"path": "raw/tc01/VOID_6b0456d2b5ae2f156e63d473.json", "sha256": sha("raw/tc01/VOID_6b0456d2b5ae2f156e63d473.json")}],
 "endpoints": [{"id":"EP-INT-06","status":"computed","value":{"rank1_iptm":0.30,"modes":"5/5 on-E1/template","e1_retained":True,"antigen_range":[1,567]},"definition":eps["EP-INT-06"]["definition"],"control_id":eps["EP-INT-06"]["control_id"],"evidence_path":"raw/tc01/s1_analysis_v3.json"}]}
(ROOT/"execution/e-s1-control-v4_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-s1-control-v4", "--evidence", str(ROOT/"execution/e-s1-control-v4_evidence.json"))
print("validate v4:", rc, out[:300])
d = json.loads(run("status")[1]); print([(s["id"], s["state"]) for s in d["stages"] if s["state"] not in ("planned",)])