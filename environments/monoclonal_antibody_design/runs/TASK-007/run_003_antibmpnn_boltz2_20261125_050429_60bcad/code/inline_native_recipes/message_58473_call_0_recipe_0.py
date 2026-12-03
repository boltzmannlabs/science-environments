import importlib.util, json, sys, sqlite3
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
target=dict(live["target"])
target["known_session_ids"]=sorted(set(target.get("known_session_ids",[])) | {"20261124_144438_45a10c","20261124_144106_4b9a2f"})
with closing(sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True)) as db:
    routes=ctrl.routing(db,home,target,None)
    print("SIMULATED with corrected known_session_ids:")
    print("  delivered_run_ids:",routes["delivered_run_ids"])
    print("  missing_return_roles:",routes["missing_return_roles"])
    print("  fully_returned_review_ids:",routes["fully_returned_review_ids"])
    print("  issues:",routes["issues"])
    led=ctrl.ledger_status(ROOT)
    print("  controller closure:",json.dumps(ctrl.closure(led,routes),indent=1))
