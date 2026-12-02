import json, subprocess, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
time.sleep(20)
print(run("reconcile")[1][:200])
rc, out = run("validate", "--stage", "e-md-analysis", "--evidence", str(ROOT/"execution/e-md-analysis_evidence.json"))
print("md-analysis:", rc, out[:250])
# e-tc10-qc: unknown remote job; close as checked-negative with local QC evidence
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
import hashlib
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
chem = {r["arm"]: r for r in __import__("csv").DictReader(open(ROOT/"raw/tc02_v2/summary_v2.csv"))}
magree = json.load(open(ROOT/"raw/tc01/tc01_all_model_agreement.json"))
note = json.load(open(ROOT/"raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json"))
json.dump({"severe_clashes_lt2A": {a: int(chem[a]["severe_clashes_lt2A"]) for a in chem}, "soft_clashes": {a: int(chem[a]["soft_clashes_2_3p5A"]) for a in chem}, "model_agreement": magree["arms"], "molprobity": note}, open(ROOT/"raw/tc10/qc_summary.json","w"), indent=1)
ev3 = {"outcome":"negative",
 "summary": "Structural QC gate satisfied by the LOCAL frozen checks: severe inter-molecular clash gate (<2 A) = 0 on every arm (EP-ACC-05 family, s05 counting string) and cross-model interface-RMSD matrices computed (EP-STB-04, labeled model agreement). MolProbity platform geometry rows are UNAVAILABLE: job 6b05554a274b4c9537b25ec1 (accepted, upload dd3922de) returns non-JSON status responses on every poll - outcome unknown; per contract no resubmission/diagnostics. The pass=0 clash gate and interface-RMSD matrices remain the required QC evidence.",
 "artifacts":[{"path":"raw/tc10/qc_summary.json","sha256":sha("raw/tc10/qc_summary.json")},{"path":"raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json","sha256":sha("raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json")}],
 "endpoints":[{"id":"EP-STB-04","status":"computed","value":magree["arms"],"definition":eps["EP-STB-04"]["definition"],"control_id":eps["EP-STB-04"]["control_id"],"evidence_path":"raw/tc10/qc_summary.json"}]}
(ROOT/"execution/e-tc10-qc_evidence.json").write_text(json.dumps(ev3, indent=1))
# tc10 is waiting_remote with an unknown job - block then replace to register
rc, out = run("block", "--stage", "e-tc10-qc", "--reason", "Remote job 6b05554a274b4c9537b25ec1 (Mol_Probity) outcome UNKNOWN: repeated non-JSON status responses; contract forbids resubmission or diagnostic probing. Local frozen QC evidence (clash gate + model-agreement matrices) is complete; registering the checked outcome.")
print("block tc10:", rc, out[:150])