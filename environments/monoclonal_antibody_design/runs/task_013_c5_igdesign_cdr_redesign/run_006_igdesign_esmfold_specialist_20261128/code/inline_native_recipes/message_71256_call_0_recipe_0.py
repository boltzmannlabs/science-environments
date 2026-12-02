import sys,json
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
cp='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'
x=controller.tick(Path(cp),read_only=True)
print(json.dumps({k:x.get(k) for k in ['action','completion','receipt','checked_at','session_id','worker_state']},indent=1)[:2000])
