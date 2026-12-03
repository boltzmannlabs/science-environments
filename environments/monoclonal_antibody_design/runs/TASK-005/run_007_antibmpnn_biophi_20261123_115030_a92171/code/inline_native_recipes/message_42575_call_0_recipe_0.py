import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# third replacement: declare file outputs directly (s1_receipt + s1_analysis)
new = json.loads((ROOT/"execution/e-s1-control-v2.json").read_text())
new["id"] = "e-s1-control-v3"
new["outputs"] = [{"path": "raw/tc01/s1_receipt_v3.json"}, {"path": "raw/tc01/s1_analysis_v3.json"}]
(ROOT/"execution/e-s1-control-v3.json").write_text(json.dumps(new, indent=1))
import shutil
rc, out = run("block", "--stage", "e-s1-control-v2", "--reason", "Directory output raw/tc01/CTRL-REF_s1_v2 cannot be content-verified by the file-only ledger artifact check (remote artifacts live inside it). Science complete and verified (job 6b045803e20bc548f6f4f2d7 Success; PASS); replacement declares the two evidence files directly.")
print("block:", rc, out[:150])
shutil.copy(ROOT/"raw/tc01/CTRL-REF_s1_v2/s1_receipt.json", ROOT/"raw/tc01/s1_receipt_v3.json")
shutil.copy(ROOT/"raw/tc01/CTRL-REF_s1_v2/s1_analysis.json", ROOT/"raw/tc01/s1_analysis_v3.json")
rc, out = run("replace-stage", "--stage", "e-s1-control-v2", "--file", str(ROOT/"execution/e-s1-control-v3.json"), "--reason", "Diagnosis: directory output unverifiable by file-only checks. Compatibility: same job evidence (6b045803e20bc548f6f4f2d7), same pass rule; slot outputs now the receipt + analysis files; extracted bundle retained under raw/tc01/CTRL-REF_s1_v2/ as provenance.")
print("replace:", rc, out[:250])
# re-validate
import hashlib
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = json.loads((ROOT/"execution/e-s1-control-v2_evidence.json").read_text())
ev["artifacts"] = [{"path": "raw/tc01/s1_receipt_v3.json", "sha256": sha("raw/tc01/s1_receipt_v3.json")}, {"path": "raw/tc01/s1_analysis_v3.json", "sha256": sha("raw/tc01/s1_analysis_v3.json")}]
for e in ev["endpoints"]: e["evidence_path"] = "raw/tc01/s1_analysis_v3.json"
(ROOT/"execution/e-s1-control-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-s1-control-v3", "--evidence", str(ROOT/"execution/e-s1-control-v3_evidence.json"))
print("validate:", rc, out[:200])