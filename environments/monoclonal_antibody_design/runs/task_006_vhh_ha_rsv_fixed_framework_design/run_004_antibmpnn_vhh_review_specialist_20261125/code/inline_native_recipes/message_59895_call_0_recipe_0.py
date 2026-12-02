from sci_tools import write_file, terminal
script = '''import sys, json
from pathlib import Path
cfg="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task6_subagent/controller.json"
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
r=controller.tick(cfg,read_only=True)
print(json.dumps({"action":r.get("action"),"completion":r.get("completion"),
 "worker_state":r.get("worker_state"),"missing":r.get("routing",{}).get("missing_return_roles"),
 "delivered":len(r.get("routing",{}).get("delivered_run_ids",[])),"issues":r.get("routing",{}).get("issues"),
 "fully_returned_review_ids":r.get("routing",{}).get("fully_returned_review_ids")},indent=2))
'''
write_file("/home/boltzmann10/.sci/cache/scratch/tick_t6.py",script)
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/tick_t6.py",timeout=120)
print(out["output"][:2500])
