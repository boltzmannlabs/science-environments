import json,sqlite3,subprocess,sys
from pathlib import Path
import controller, native_helpers as native
HOME=Path('/home/boltzmann10/.sci')
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
with sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True) as db:
    r=controller.routing(db,HOME,cfg['target'])
print('fresh delivered present?', [x for x in ['sa-0-95a5888e','sa-0-58f68669','sa-0-20052eb1','sa-0-56ab76b5','sa-0-f3f92062'] if x in r['delivered_run_ids']])
print('missing roles now:', r['missing_return_roles'])
print('all delivered:', r['delivered_run_ids'])
# Hypothetical ledger returns with old IDs replaced by fresh:
res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',cfg['task_root'],'status'],capture_output=True,text=True)
led=json.loads(res.stdout)
mapping={'sa-0-13eeb670':'sa-0-95a5888e','sa-1-6f7568c3':'sa-0-58f68669','sa-2-70f8dcf6':'sa-0-20052eb1'}
for rr in led['returns']:
    if rr['native_run_id'] in mapping: rr['native_run_id']=mapping[rr['native_run_id']]
print('simulated closure:',controller.closure(led,r))
