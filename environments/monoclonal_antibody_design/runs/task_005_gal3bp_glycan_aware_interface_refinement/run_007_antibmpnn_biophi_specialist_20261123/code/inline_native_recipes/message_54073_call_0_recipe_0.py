import json, subprocess
from pathlib import Path

ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# 1) Current ledger status: returns + reviews exactly as stored
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
print("=== LEDGER returns ===")
for r in st.get("returns", []):
    print(" ", json.dumps(r))
print("=== LEDGER reviews ===")
for r in st.get("reviews", []):
    print(" ", json.dumps(r))
print("=== completion ===", json.dumps(st.get("completion")))

# 2) Task-level controller latest.json top-level completion + key fields
ctl = json.loads((ROOT/"monitor/latest.json").read_text())
print("\n=== TASK CONTROLLER latest.json keys ===", list(ctl.keys()))
print("worker_state:", ctl.get("worker_state"))
print("routing.delivered_run_ids:", ctl["routing"].get("delivered_run_ids"))
print("routing.fully_returned_review_ids:", ctl["routing"].get("fully_returned_review_ids"))
print("routing.missing_return_roles:", ctl["routing"].get("missing_return_roles"))
# find any completion/closure field at top
for k in ("completion","closure"):
    if k in ctl:
        print(k, json.dumps(ctl[k]))
# recompute closure using controller functions
import sys
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
rec = controller.closure(st, ctl["routing"])
print("RECOMPUTED closure from current ledger + task routing:", json.dumps(rec))