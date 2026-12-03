import json,sqlite3,subprocess,sys
from pathlib import Path
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task2_subagent/controller.json'))
HOME=Path('/home/boltzmann10/.sci')
res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',cfg['task_root'],'status'],capture_output=True,text=True)
ledger=json.loads(res.stdout)
with sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True) as db: r=controller.routing(db,HOME,cfg['target'])
print('task2 ledger:',ledger['completion']['complete'],'| returns:',[x['native_run_id'] for x in ledger['returns']])
print('task2 closure:',controller.closure(ledger,r))
