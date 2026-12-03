import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import controller
from ledger import Ledger
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task16_subagent/controller.json'))
st=Ledger(R).status()
routes=controller.routing(sqlite3.connect('/home/boltzmann10/.sci/state.db'),Path('/home/boltzmann10/.sci'),c['target'])
r=controller.closure(st,routes)
print('closure complete=',r.get('complete'))
print('issues=',r.get('issues'))
print('missing_return_roles=',r.get('missing_return_roles'))
