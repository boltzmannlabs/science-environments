import json, subprocess, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
# copy mutation record into seqq_v3 (evidence-file scope) and point EP-SEQ-02 there
import hashlib, csv
rows = list(csv.reader(open(ROOT/"inputs/candidate_mutation_record.csv")))
sub = [r for r in rows if r[0] in ("G3BP-F1-02","G3BP-F1-15","G3BP-F1-33","G3BP-F1-34","G3BP-F1-37")]
with open(ROOT/"raw/seqq_v3/mutation_record_evaluated_arms.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(rows[0]); w.writerows(sub)
ev = json.loads((ROOT/"execution/e-seq-quality-v3_evidence.json").read_text())
for e in ev["endpoints"]:
    if e["id"]=="EP-SEQ-02": e["evidence_path"]="raw/seqq_v3/mutation_record_evaluated_arms.csv"
ev["artifacts"].append({"path":"raw/seqq_v3/mutation_record_evaluated_arms.csv","sha256":hashlib.sha256((ROOT/"raw/seqq_v3/mutation_record_evaluated_arms.csv").read_bytes()).hexdigest()})
(ROOT/"execution/e-seq-quality-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-seq-quality-v3", "--evidence", str(ROOT/"execution/e-seq-quality-v3_evidence.json"))
print("seqq-v3:", rc, out[:250])