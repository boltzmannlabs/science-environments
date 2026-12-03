import json, subprocess, sqlite3
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
st=json.loads(run('status').stdout)
sys_path='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign'
import sys; sys.path.insert(0,sys_path)
import controller
home=Path('/home/boltzmann10/.sci')
# use this session's controller config for the recovery chat? find recovery controller config
import glob
cfgs=glob.glob('/home/boltzmann10/MONOCLONAL_SUBAGENT/**/benchmark_recovery*task5*/controller.json',recursive=True)+glob.glob('/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery*/task5_subagent/controller.json')
print('controller configs:',cfgs[:5])
# The recovery runs in THIS session (20261123_115030_a92171) whose config target may be original; use recovery root explicitly
target={'session_id':'20261123_115030_a92171','task_root':str(REC),'known_session_ids':['20261123_115030_a92171']}
db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
routes=controller.routing(db,home,target)
print('controller closure:',json.dumps(controller.closure(st,routes)))
print('missing roles:',routes['missing_return_roles'],'delivered:',len(routes['delivered_run_ids']),'review chain:',routes['fully_returned_review_ids'])
db.close()