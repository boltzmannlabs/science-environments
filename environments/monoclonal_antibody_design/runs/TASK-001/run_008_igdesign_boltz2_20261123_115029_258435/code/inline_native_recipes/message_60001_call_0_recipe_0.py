import json,sqlite3,subprocess,sys
from pathlib import Path
import controller
for n in ('task1','task2'):
    cfg=json.load(open(f'/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/{n}_subagent/controller.json'))
    res=subprocess.run([sys.executable,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',cfg['task_root'],'status'],capture_output=True,text=True)
    led=json.loads(res.stdout)
    with sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True) as db: r=controller.routing(db,Path('/home/boltzmann10/.sci'),cfg['target'])
    print(n,'closure:',controller.closure(led,r))
