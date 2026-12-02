import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
import controller
from ledger import Ledger
NR=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json'))
ledger=Ledger(NR).status()
v=max((float(s.get('updated',0)) for s in ledger['stages'] if s.get('state')=='completed' and not s.get('superseded_by')),default=0)
print('validated_at',v)
print('ledger review ids',[x.get('native_run_id') or x.get('run_id') for x in ledger.get('reviews',[])])
home=Path(cfg['home']);target=cfg['target']
with sqlite3.connect('file:'+str(home)+'/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db,home,target)
by={e['run_id']:e for e in routes['edges']}
for rid in routes['fully_returned_review_ids']:
    print('review',rid,'started',by.get(rid,{}).get('started_at'))
print('closure',controller.closure(ledger,routes))
