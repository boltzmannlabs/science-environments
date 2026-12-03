import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# record the void submission honestly under the e-s1-control stage
print(run("record-job", "--stage", "e-s1-control", "--job-id", "6b0456d2b5ae2f156e63d473", "--state", "failed"))
(ROOT/"raw/tc01/VOID_6b0456d2b5ae2f156e63d473.json").write_text(json.dumps({
 "job_id": "6b0456d2b5ae2f156e63d473", "job_name": "Multimer_Structure_Prediction", "status": "VOID - not a scientific result",
 "reason": "MAIN submitted a hand-typed colon-joined input string that was corrupted (signal-peptide prefix + invalid characters + truncated/garbled antigen). Output of this job, if any, is scientifically void and must not be used. A corrected submission built programmatically from ref_rank1_clean.pdb chain C (mature 1-567) + controls.json replaces it.",
 "recorded": "2026-11-23"}, indent=1))
print("void recorded")