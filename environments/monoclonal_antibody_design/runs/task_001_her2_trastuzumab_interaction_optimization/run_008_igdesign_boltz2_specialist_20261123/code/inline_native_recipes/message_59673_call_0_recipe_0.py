import json,sqlite3,subprocess,sys
from pathlib import Path
import controller
HOME=Path('/home/boltzmann10/.sci')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
# Simulate ledger with fresh native ids for the 3 roles (using letters that match sa-id regex) and see closure.
res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',cfg['task_root'],'status'],capture_output=True,text=True)
ledger=json.loads(res.stdout)
with sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True) as db:
    routes=controller.routing(db,HOME,cfg['target'])
print('closure only needs delivered_run_ids to contain ledger native ids; old ones absent')
print('delivered:',routes['delivered_run_ids'])
print('ledger returns:',[r['native_run_id'] for r in ledger['returns']])
