import json, subprocess, sys, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
print("ledger check-complete:", json.dumps(st['completion']))

sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller, native_helpers as native
home = Path("/home/boltzmann10/.sci")
db = sqlite3.connect(f"file:{home}/state.db?mode=ro", uri=True); db.row_factory=sqlite3.Row
target = {'session_id':'20261123_115030_a92171','task_root':str(ROOT),'known_session_ids':[]}
routes = controller.routing(db, home, target)
rec = controller.closure(st, routes)
print("\ncontroller closure with current ledger+fresh native routes:")
print(json.dumps(rec, indent=1))
print("\ndelivered_run_ids:", routes['delivered_run_ids'])
print("fully_returned_review_ids:", routes['fully_returned_review_ids'])
db.close()