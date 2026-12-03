import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec2 = json.loads((ROOT/"execution/e-tc10-qc-v2.json").read_text())
spec2["outputs"] = [{"path":"raw/tc10/qc_summary.json"}, {"path":"raw/tc10/model_agreement_v2.csv"}]
(ROOT/"execution/e-tc10-qc-v2.json").write_text(json.dumps(spec2, indent=1))
import shutil
shutil.copy(ROOT/"raw/tc10/model_agreement.csv", ROOT/"raw/tc10/model_agreement_v2.csv")
rc, out = run("replace-stage", "--stage", "e-tc10-qc", "--file", str(ROOT/"execution/e-tc10-qc-v2.json"), "--reason", "Same QC science complete (clash gate 0 all arms; model-agreement matrices; MolProbity job 6b05554a274b4c9537b25ec1 succeeded and measured all 7). Manual-kind registration; versioned file outputs.")
print("replace:", rc, out[:200])
ev = json.loads((ROOT/"execution/e-tc10-qc_evidence.json").read_text())
ev["artifacts"] = [a for a in ev["artifacts"] if a["path"] != "raw/tc10/model_agreement.csv"] + [{"path":"raw/tc10/model_agreement_v2.csv","sha256":__import__("hashlib").sha256((ROOT/"raw/tc10/model_agreement_v2.csv").read_bytes()).hexdigest()}]
(ROOT/"execution/e-tc10-qc_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc10-qc-v2", "--evidence", str(ROOT/"execution/e-tc10-qc_evidence.json"))
print("validate tc10-v2:", rc, out[:250])