import json,sqlite3,subprocess,sys
from pathlib import Path
import controller
cfgp=Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json')
cfg=json.loads(cfgp.read_text())
print('task_root:',cfg['task_root'])
# use controller.tick read_only (its own acceptance check)
report=controller.tick(str(cfgp), read_only=True)
print('tick:',json.dumps(report,indent=1)[:900])
# direct closure with live config
with sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True) as db:
    r=controller.routing(db,Path('/home/boltzmann10/.sci'),cfg['target'])
res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',cfg['task_root'],'status'],capture_output=True,text=True)
led=json.loads(res.stdout)
print('LIVE closure:',controller.closure(led,r))
print('LIVE ledger complete:',led['completion']['complete'])
