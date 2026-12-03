import json, hashlib, subprocess, sqlite3, sys
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

# 1) Verify fresh review artifact hash independently
rv = ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json"
h = hashlib.sha256(rv.read_bytes()).hexdigest()
print("fresh review artifact sha256:", h)
print("expected 78b1b04a...:", h == "78b1b04a6ea823cf63b417305e533de96dea67ccc57853fb020fb9736322d932")
d = json.loads(rv.read_text())
print("verdict:", d.get("verdict"), "| phase:", d.get("phase"), "| native_run_id:", d.get("native_run_id"), "| worker:", d.get("worker"))
print("unresolved_required:", d.get("unresolved_required"), "| blockers:", d.get("blockers"))

# 2) Verify the fresh leaf is a REAL native return: re-run task controller routing against state.db
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller, native_helpers as native

home = "/home/boltzmann10/.sci"
# locate state.db
dbs = list(Path(home).rglob("state.db"))
print("\nstate.db candidates:", [str(x) for x in dbs][:10])

# Use the controller's own monitor snapshot regeneration entry if present
import inspect
print("controller functions:", [n for n,o in inspect.getmembers(controller, inspect.isfunction)])