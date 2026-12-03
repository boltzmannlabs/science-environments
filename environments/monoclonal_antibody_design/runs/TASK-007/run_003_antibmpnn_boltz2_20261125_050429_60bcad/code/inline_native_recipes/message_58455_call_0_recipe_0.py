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
cfg=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/task7_hy4_recovery_20261125T072736Z/task7_subagent/controller.before.json"))
target=dict(cfg["target"])
with closing(sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True)) as db:
    # BEFORE (current config)
    before=ctrl.routing(db,home,target,None)
    print("BEFORE missing_return_roles:",before["missing_return_roles"])
    print("BEFORE delivered:",before["delivered_run_ids"])
    # AFTER: add the actual parent session of the 5 research returns
    target2=dict(target)
    target2["known_session_ids"]=sorted(set(target.get("known_session_ids",[])) | {"20261124_144438_45a10c"})
    after=ctrl.routing(db,home,target2,None)
    print("AFTER  missing_return_roles:",after["missing_return_roles"])
    print("AFTER  delivered:",after["delivered_run_ids"])
    print("AFTER  fully_returned_review_ids:",after["fully_returned_review_ids"])
    print("AFTER  errors:",after["issues"])
    led=ctrl.ledger_status(ROOT)
    closure=ctrl.closure(led,after)
    print("AFTER  controller closure:",json.dumps(closure,indent=1))
