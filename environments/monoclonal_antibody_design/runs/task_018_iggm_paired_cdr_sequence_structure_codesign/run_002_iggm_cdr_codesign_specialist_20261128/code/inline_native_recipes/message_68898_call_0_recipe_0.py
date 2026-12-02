import sys,json,pathlib
sys.path.insert(0,'.')
import migrate_one as m
CFG=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/controller.json')
r=m.controller.tick(CFG,read_only=True)
print(json.dumps({k:r.get(k) for k in ['checked_at','task_root','session_id','worker_state','action','completion']},indent=2)[:1800])
