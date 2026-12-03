import sys,json,sqlite3
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
c=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task16_subagent/controller.json'))
led=sqlite3.connect(R+'/.execution/ledger.sqlite3')
# build ledger status via ledger module
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
st=Ledger(R).status()
routes=controller.routing(sqlite3.connect('/home/boltzmann10/.sci/state.db'),'/home/boltzmann10/.sci',c['target'])
r=controller.closure(st,routes)
print('closure complete=',r.get('complete'),'issues=',r.get('issues'),'missing=',r.get('missing_return_roles'))
