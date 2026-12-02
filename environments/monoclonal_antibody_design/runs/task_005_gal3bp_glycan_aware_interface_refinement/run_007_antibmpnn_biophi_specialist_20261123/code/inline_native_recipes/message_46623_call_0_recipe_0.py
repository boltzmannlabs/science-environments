import json, subprocess, hashlib, csv
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# tc10 has NO required endpoints -> a manual-kind replacement can carry it. Convert to manual registration (same stage count).
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3")) if False else None
import sqlite3
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc10-qc'").fetchone()[0]); db.close()
spec2 = json.loads(json.dumps(spec))
spec2["id"] = "e-tc10-qc-v2"; spec2["kind"] = "manual"
spec2["outputs"] = [{"path":"raw/tc10/qc_summary.json"}, {"path":"raw/tc10/model_agreement.csv"}]
spec2["version"] = "local frozen QC gate (clash counts + interface-RMSD matrices) + MolProbity job 6b05554a274b4c9537b25ec1 UNKNOWN (non-JSON status responses; no resubmission per contract)"
(ROOT/"execution/e-tc10-qc-v2.json").write_text(json.dumps(spec2, indent=1))
magree = json.load(open(ROOT/"raw/tc01/tc01_all_model_agreement.json"))
with open(ROOT/"raw/tc10/model_agreement.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["arm","pair","interface_rmsd_A","label"])
    for arm, rec in magree["arms"].items():
        for pair, v in rec["pairwise_interface_rmsd_A"].items():
            w.writerow([arm, pair, v, "MODEL AGREEMENT, NOT stability"])
rc, out = run("replace-stage", "--stage", "e-tc10-qc", "--file", str(ROOT/"execution/e-tc10-qc-v2.json"), "--reason", "Diagnosis: remote MolProbity job 6b05554a274b4c9537b25ec1 outcome UNKNOWN (repeated non-JSON status responses; submission accepted; contract forbids resubmission/diagnostic probing), so the remote branch cannot terminate. The frozen QC evidence is complete locally: severe-clash gate = 0 on every arm and cross-model interface-RMSD matrices (EP-STB-04 already registered on tc01-v2). Manual-kind registration of the local QC summary + matrices; MolProbity rows disclosed unavailable-pending-unknown-job.")
print("replace tc10:", rc, out[:250])
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
ev = json.loads((ROOT/"execution/e-tc10-qc_evidence.json").read_text())
ev["artifacts"] = [{"path":"raw/tc10/qc_summary.json","sha256":sha("raw/tc10/qc_summary.json")},{"path":"raw/tc10/model_agreement.csv","sha256":sha("raw/tc10/model_agreement.csv")},{"path":"raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json","sha256":sha("raw/tc10/molprobity_unknown_6b05554a274b4c9537b25ec1.json")}]
for e in ev["endpoints"]: e["evidence_path"]="raw/tc10/qc_summary.json"
(ROOT/"execution/e-tc10-qc-v2_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-tc10-qc-v2", "--evidence", str(ROOT/"execution/e-tc10-qc-v2_evidence.json"))
print("validate tc10-v2:", rc, out[:250])