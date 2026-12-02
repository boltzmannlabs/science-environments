import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
ev = json.loads((ROOT/"execution/e-seq-quality-v3_evidence.json").read_text())
for e in ev["endpoints"]:
    if e["id"]=="EP-SEQ-04":
        e["status"]="negative"
        e["value"]="NOT COVERED: BioPhi/OASis-class humanness scanner unavailable (BioPhi env import broken, verified 2026-11-23; 0/138 platform catalog matches). Germline identity deliberately NOT substituted for an OASis humanness score. Humanness scores are never claimed as reduced immunogenicity."
        e["evidence_path"]="raw/seqq_v3/seq_quality.json"
ev["summary"] = ev["summary"] + " EP-SEQ-04 recorded as a valid checked-negative non-coverage with reason (not an invented score)."
(ROOT/"execution/e-seq-quality-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-seq-quality-v3", "--evidence", str(ROOT/"execution/e-seq-quality-v3_evidence.json"))
print("seqq-v3:", rc, out[:250])