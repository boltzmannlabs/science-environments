import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# register unknown remote job on e-tc10-qc
rc, out = run("record-job", "--stage", "e-tc10-qc", "--job-id", "6b05554a274b4c9537b25ec1", "--state", "unknown")
print("record-job:", rc, out[:200])
note = {"job_id": "6b05554a274b4c9537b25ec1", "job_name": "Mol_Probity", "state": "UNKNOWN",
 "observation": "Two boltzmann_status polls returned 'Status response was not valid JSON; job outcome is unknown' (identical args; loop warning issued). Submission itself was accepted (receipt 3082c74452f143faa45b6ad628e5a489; upload dd3922deee8a4d89a673a3e9897df9e9).",
 "action": "Per contract: no resubmission, no diagnostic scripts. Job stays unknown; recheck only on explicit new request or service fix. Local severe/soft clash gate (EP-ACC-05) and interface-RMSD model-agreement matrices (EP-STB-04) already provide the required QC evidence; MolProbity geometry rows are supplementary and recorded unavailable-pending-this-job.",
 "recorded": "2026-11-24"}
(ROOT/"raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json").write_text(json.dumps(note, indent=1))
print("note written")