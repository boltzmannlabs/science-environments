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
        e["reason"]="Checked non-coverage: BioPhi/OASis-class scanner is the required implementation for EP-SEQ-04 and it was directly verified broken on this host on 2026-11-23 (rl_biophi env import fails: 'No module named biophi'; base env ModuleNotFoundError; conda env biophi binary fails identically), and the installed canonical Boltzmann catalog (130 tools) contains zero humanness/OASis-class jobs (pattern sweep). No qualified alternative exists in the authorized tool set; germline identity is scientifically non-equivalent and was deliberately not substituted. Humanness scores are never claimed as reduced immunogenicity."
        e["value"] = None
(ROOT/"execution/e-seq-quality-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run("validate", "--stage", "e-seq-quality-v3", "--evidence", str(ROOT/"execution/e-seq-quality-v3_evidence.json"))
print("seqq-v3:", rc, out[:250])