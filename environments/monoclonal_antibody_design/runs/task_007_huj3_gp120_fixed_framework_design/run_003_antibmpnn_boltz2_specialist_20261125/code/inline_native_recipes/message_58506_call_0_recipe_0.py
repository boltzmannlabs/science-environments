import importlib.util, sys, json, copy
from pathlib import Path
ARCH=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture")
TRANSPORT=ARCH.parent/"fresh_mab_campaign_20261120T071458Z/monitor"
sys.path.insert(0,str(TRANSPORT))
import native_helpers as native
spec=importlib.util.spec_from_file_location("ctrl",ARCH/"native_campaign/controller.py")
ctrl=importlib.util.module_from_spec(spec); spec.loader.exec_module(ctrl)
import sqlite3
from contextlib import closing
home=Path("/home/boltzmann10/.sci")
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
cfg=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json"))
target=cfg["target"]
with closing(sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True)) as db:
    routes=ctrl.routing(db,home,target,None)
    led=ctrl.ledger_status(ROOT)
    cl=ctrl.closure(led,routes)
print("Closure with repaired LIVE config:")
print(json.dumps(cl,indent=1))
print("\nmissing_return_roles:",routes["missing_return_roles"])
print("delivered:",routes["delivered_run_ids"])
