import json,sqlite3,subprocess,sys,copy
from pathlib import Path
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
with sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True) as db: r=controller.routing(db,Path('/home/boltzmann10/.sci'),cfg['target'])
c2=copy.deepcopy(cfg); c2['task_root']='/tmp/t1_rebuild_rehearsal/execution_closure_v2'
res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',c2['task_root'],'status'],capture_output=True,text=True)
led=json.loads(res.stdout)
print('ledger returns:',[x['native_run_id'] for x in led['returns']])
print('closure:',controller.closure(led,r))
