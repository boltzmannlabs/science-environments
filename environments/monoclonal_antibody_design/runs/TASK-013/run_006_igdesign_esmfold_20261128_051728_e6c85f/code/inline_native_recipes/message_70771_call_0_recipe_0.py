import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'))
home=Path(cfg['home']); db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True)
# check routing with current config (known_session_ids) - does it now include new leaves?
live=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'))
routes=controller.routing(db,home,live['target'])
print("current delivered:",routes['delivered_run_ids'])
for rid in ['sa-0-41d1507e','sa-0-a275cb15','sa-0-f8867736']:
    print(rid,"delivered?",rid in routes['delivered_run_ids'])
# try adding the new session id from native receipt
n=dict(live['target']); n['known_session_ids']=list(n['known_session_ids'])+['20261128_135130_14a628']
r2=controller.routing(db,home,n)
print("with new session delivered:",r2['delivered_run_ids'])
print("new leaf delivered?",'sa-0-41d1507e' in r2['delivered_run_ids'])
