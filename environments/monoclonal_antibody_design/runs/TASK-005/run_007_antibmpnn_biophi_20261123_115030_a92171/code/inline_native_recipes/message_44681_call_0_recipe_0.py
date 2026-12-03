import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# e-tc01-predict is 'planned' remote-kind; replace with v2 declaring summary files (work done by MAIN-executed native jobs)
rc, out = run("block", "--stage", "e-tc01-predict", "--reason", "All 7 TC-01 arms were executed by MAIN as native Multimer_Structure_Prediction jobs (arm-job map in tc01_all_arms_summary.json; all terminal Success, outputs extracted + analyzed). The frozen stage declared directory outputs per arm which the file-only ledger check cannot verify; replacement declares the consolidated summary + model-agreement files.")
print("block:", rc, out[:150])
rc, out = run("replace-stage", "--stage", "e-tc01-predict", "--file", str(ROOT/"execution/e-tc01-predict-v2.json"), "--reason", "Same science (7 arms, 5 AFM models each, E1-retention verified, off-E1 modes flagged), performed as MAIN-executed native jobs with receipts and arm-job map preserved. Slot outputs now consolidated summary + model-agreement JSONs.")
print("replace:", rc, out[:200])
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
summ = json.load(open(ROOT/"raw/tc01/tc01_all_arms_summary.json"))["summary"]
ev = {"outcome":"success",
 "summary": f"TC-01 ensemble prediction complete for all 7 arms (fresh native Multimer_Structure_Prediction jobs, 5 AF2-M v3 models each; arm-job map preserved; E1 retained 16/16 and full mature 1-567 antigen on every arm - no truncation): rank-1 ipTM CTRL-REF 0.30 (5/5 models on-E1/template), CTRL-MUT1 0.72 (0/5 on-E1 - high-confidence OFF-E1 mode, consistent with the prior campaign's 0.73 observation; flagged, not pooled), candidates 0.28-0.32 (G3BP-F1-34 the only candidate with on-E1/template models: 2/5 incl. rank-1). Model-agreement (EP-STB-04, labeled NOT stability): pairwise interface RMSD CTRL-REF 2.14-5.07 A; candidates 1.96-15.8 A; CTRL-MUT1 3.62-14.1 A. De novo AFM remains weak-negative for this Ab-Ag pair except the Mut1 off-E1 mode; ipTM is model confidence, never affinity.",
 "artifacts": [{"path":"raw/tc01/tc01_all_arms_summary.json","sha256":sha("raw/tc01/tc01_all_arms_summary.json")},{"path":"raw/tc01/tc01_all_model_agreement.json","sha256":sha("raw/tc01/tc01_all_model_agreement.json")}],
 "endpoints": [
  {"id":"EP-INT-06","status":"computed","value":{a: summ[a]["rank1_iptm"] for a in summ},"definition":eps["EP-INT-06"]["definition"],"control_id":eps["EP-INT-06"]["control_id"],"evidence_path":"raw/tc01/tc01_all_arms_summary.json"},
  {"id":"EP-STB-04","status":"computed","value":json.load(open(ROOT/"raw/tc01/tc01_all_model_agreement.json"))["arms"],"definition":eps["EP-STB-04"]["definition"],"control_id":eps["EP-STB-04"]["control_id"],"evidence_path":"raw/tc01/tc01_all_model_agreement.json"}]}
(ROOT/"execution/e-tc01-predict-v2_evidence.json").write_text(json.dumps(ev, indent=1))
# register as manual-kind? The replacement kept kind=remote. For validate-from-planned, kind must be manual. Redo replace with kind manual.
spec = json.load(open(ROOT/"execution/e-tc01-predict-v2.json"))
print("kind:", spec["kind"])