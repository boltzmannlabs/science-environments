from sci_tools import terminal
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
import controller
from ledger import Ledger
RR=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json'))
ledger=Ledger(RR).status()
v=max((float(s.get('updated',0)) for s in ledger['stages'] if s.get('state')=='completed' and not s.get('superseded_by')),default=0)
print('recovery validated_at',v)
print('recovery review run_ids',[x.get('native_run_id') or x.get('run_id') for x in ledger.get('reviews',[])])
home=Path(cfg['home']); target=cfg['target']
with sqlite3.connect('file:'+str(home)+'/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db,home,target)
print('delivered reviews:',routes['fully_returned_review_ids'])
by={e['run_id']:e for e in routes['edges']}
for rid in routes['fully_returned_review_ids']:
    print('  ',rid,'started_at',by.get(rid,{}).get('started_at'))
print('closure:',controller.closure(ledger,routes))
PY
""", timeout=60)
print(r["output"][:3500])
