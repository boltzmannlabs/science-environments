from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sys, json, sqlite3, time
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
import controller
from ledger import Ledger
root='{ROOT}'
ledger=Ledger(root).status()
validated_at=max((float(s.get('updated',0)) for s in ledger['stages'] if s.get('state')=='completed' and not s.get('superseded_by')), default=0)
print('validated_at epoch:',validated_at, time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(validated_at)))
print('reviews:', [(x.get('native_run_id'),x.get('phase'),x.get('verdict')) for x in ledger.get('reviews',[])])
# routing
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json'))
home=cfg['home']; target=cfg['target']
with sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db, home, target)
print('fully_returned_review_ids:', routes['fully_returned_review_ids'])
b={e['run_id']:e for e in routes['edges']}
for rid in routes['fully_returned_review_ids']:
    e=b.get(rid,{})
    print(' review',rid,'started_at',e.get('started_at'),time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(float(e.get('started_at') or 0))))
print('closure:', controller.closure(ledger, routes))
PY
""", timeout=60)
print(r["output"][:4000])
