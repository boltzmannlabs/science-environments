import json, subprocess, sys, sqlite3, copy
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)

sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
home=Path("/home/boltzmann10/.sci")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
cfgp=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json")
cfg=json.loads(cfgp.read_text())
target={'session_id':cfg['target']['session_id'],'task_root':str(ROOT),'known_session_ids':cfg['target']['known_session_ids']}
routes=controller.routing(db,home,target)
print("BASE closure:", json.dumps(controller.closure(st,routes)))
print("returns keys:", [(r['native_run_id'],r['worker']) for r in st['returns']])

# Simulate: drop auxiliary duplicate (sa-1-c4a5e0e0 with -nativekey findings), re-key stale alias -> sa-1-c4a5e0e0
sim=copy.deepcopy(st)
sim['returns']=[dict(r) for r in st['returns'] if r['native_run_id']!='sa-1-c4a5e0e0']
for r in sim['returns']:
    if r['native_run_id']=='task5_subagent':
        r['native_run_id']='sa-1-c4a5e0e0'
print("SIM closure:", json.dumps(controller.closure(sim,routes)))
db.close()