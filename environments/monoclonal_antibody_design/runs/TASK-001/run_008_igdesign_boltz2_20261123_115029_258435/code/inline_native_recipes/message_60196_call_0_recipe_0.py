import json,sqlite3,subprocess,sys
from pathlib import Path
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
r0=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','/tmp/t1_rehearsal','status'],capture_output=True,text=True)
led=json.loads(r0.stdout)
with sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True) as db: routes=controller.routing(db,Path('/home/boltzmann10/.sci'),cfg['target'])
print(controller.closure(led,routes))
