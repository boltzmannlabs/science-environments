import importlib.util, json, sys, sqlite3, shutil
from contextlib import closing
from pathlib import Path
ARCH=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture")
TRANSPORT=ARCH.parent/"fresh_mab_campaign_20261120T071458Z/monitor"
sys.path.insert(0,str(TRANSPORT))
import native_helpers as native
spec=importlib.util.spec_from_file_location("ctrl",ARCH/"native_campaign/controller.py")
ctrl=importlib.util.module_from_spec(spec); spec.loader.exec_module(ctrl)
home=Path("/home/boltzmann10/.sci")
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
live=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json"))
# minimal: add ONLY the real parent session of the 5 returns
t=dict(live["target"])
t["known_session_ids"]=sorted(set(t.get("known_session_ids",[])) | {"20261124_144438_45a10c"})
with closing(sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True)) as db:
    r=ctrl.routing(db,home,t,None)
    print("Minimal fix (only 144438):")
    print("  delivered:",r["delivered_run_ids"])
    print("  missing:",r["missing_return_roles"])
    print("  closure:",ctrl.closure(ctrl.ledger_status(ROOT),r))
