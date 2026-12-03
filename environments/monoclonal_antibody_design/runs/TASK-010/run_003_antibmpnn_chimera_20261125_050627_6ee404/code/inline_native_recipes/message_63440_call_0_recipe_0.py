from sci_tools import terminal
r=terminal("""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
sys.path.insert(0,'/home/boltzmann10/Agent-Scientist')
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task10_subagent/controller.json'))
home=Path(cfg['home']);target=cfg['target']
with sqlite3.connect('file:'+str(home)+'/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db,home,target)
print('failed_output_contract_run_ids:',routes['failed_output_contract_run_ids'])
by={e['run_id']:e for e in routes['edges']}
for rid in ['sa-0-2c81f6bc','sa-0-ecb006b7','sa-0-bae83969']:
    e=by.get(rid,{})
    print(rid,'specialist',e.get('specialist'),'parent',e.get('parent_run_id'),'parent_name',e.get('parent'),'started',e.get('started_at'),'status',e.get('status'))
PY
""", timeout=60)
print(r["output"][:3000])
