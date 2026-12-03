import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
plan = json.load(open(ROOT/"execution/plan.json"))
old = next(s for s in plan["stages"] if s["id"] == "e-s1-control")
new = json.loads(json.dumps(old)); new["id"] = "e-s1-control-v2"
new["version"] = "Multimer_Structure_Prediction platform; corrected programmatic input (void submission 6b0456d2b5ae2f156e63d473 recorded failed: hand-typed corrupted string)"
new["outputs"] = [{"path": "raw/tc01/CTRL-REF/"}, {"path": "raw/tc01/s1_receipt.json"}]
(ROOT/"execution/e-s1-control-v2.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "e-s1-control", "--file", str(ROOT/"execution/e-s1-control-v2.json"), "--reason", "Diagnosis: first submission 6b0456d2b5ae2f156e63d473 was VOID (MAIN hand-typed a corrupted input string: signal-peptide prefix, invalid characters, truncated antigen); recorded failed. Corrected input built programmatically from ref_rank1_clean.pdb chain C (mature 1-567) + controls.json and submitted as 6b045803e20bc548f6f4f2d7 (accepted). Compatibility: same workflow/operation/control definition/pass rule; only the corrupted attempt is superseded. Versioned outputs under raw/tc01.")
print("replace:", rc, out[:300])
rc, out = run("record-job", "--stage", "e-s1-control-v2", "--job-id", "6b045803e20bc548f6f4f2d7", "--state", "accepted")
print("record-job:", rc, out[:200])