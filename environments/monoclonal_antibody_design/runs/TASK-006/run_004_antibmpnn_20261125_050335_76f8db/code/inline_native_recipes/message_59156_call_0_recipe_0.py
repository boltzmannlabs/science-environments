from sci_tools import write_file
script = '''import sys, json, sqlite3, copy
from pathlib import Path
ARCH=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
sys.path.insert(0,str(ARCH))
import controller
cfgpath=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task6_subagent/controller.json")
cfg=json.loads(cfgpath.read_text())
home=Path(cfg["home"])
target=cfg["target"]
root=Path(cfg["task_root"])
sys.path.insert(0,cfg["agent_root"])
with sqlite3.connect(f"file:{home/'state.db'}?mode=ro",uri=True) as db:
    db.row_factory=sqlite3.Row
    # baseline
    routes=controller.routing(db,str(home),target,None)
    ledger=controller.ledger_status(root)
    print("BASE closure:",json.dumps(controller.closure(ledger,routes),indent=2))
    print("BASE delivered:",routes["delivered_run_ids"])
    print("BASE missing roles:",routes["missing_return_roles"])
    print("BASE issues:",routes["issues"])
    print("BASE edges:")
    for e in routes["edges"]: print(" ",e["run_id"],e["specialist"],e["status"],"parent",e["parent"],"valid",e["valid"])
    print("BASE fully_returned_review_ids:",routes["fully_returned_review_ids"])
    # candidate session IDs from real receipts
    candidates=["20261124_143127_73ae5c","20261124_143321_90e264","20261124_144231_d8be23",
                "20261124_150655_1a487e","20261124_150655_8d172e","20261124_150656_18e4ee",
                "20261124_155230_269c01","20261124_161644_b8c4f8",
                "20261125_072501_4fc1db","20261125_072622_2e6097","20261125_072715_db6462"]
    t2=copy.deepcopy(target)
    t2["known_session_ids"]=sorted(set(t2.get("known_session_ids",[]))|set(candidates))
    routes2=controller.routing(db,str(home),t2,None)
    print("WITH-CAND closure:",json.dumps(controller.closure(ledger,routes2),indent=2))
    print("WITH-CAND delivered:",routes2["delivered_run_ids"])
    print("WITH-CAND missing roles:",routes2["missing_return_roles"])
    print("WITH-CAND issues:",routes2["issues"])
    print("WITH-CAND fully_returned_review_ids:",routes2["fully_returned_review_ids"])
    for e in routes2["edges"]: print(" ",e["run_id"],e["specialist"],e["status"],"parent",e["parent"],"valid",e["valid"])
'''
write_file("/home/boltzmann10/.sci/cache/scratch/closure_probe_t6.py",script)
