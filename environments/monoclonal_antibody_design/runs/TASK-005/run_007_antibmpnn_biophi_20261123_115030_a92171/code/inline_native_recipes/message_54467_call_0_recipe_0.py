import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
snap = st['completion']['results_sha256']
print("results_snapshot (must match in review):", snap)
print("plan_sha256 (must match):", st['plan_sha256'])
# artifact verify via ledger's own parser semantics
import sqlite3, hashlib
art = ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json"
print("artifact exists:", art.exists(), "sha:", hashlib.sha256(art.read_bytes()).hexdigest())
# check findings schema of fresh review satisfy import-return requirements (in case needed)
d=json.loads(art.read_text())
req=('basis','sources','uncertainty','affected_stages','owner')
for f in d['findings']:
    missing=[k for k in req if k not in f]
    if missing or not f.get('finding_id') or not f.get('claim'):
        print("FINDING SCHEMA ISSUE:", f.get('finding_id'), missing)