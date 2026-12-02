import json, sqlite3, sys
from pathlib import Path
home=Path('/home/boltzmann10/.sci')
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st=json.loads(__import__('subprocess').run([Py,L,"--root",str(REC),"status"],capture_output=True,text=True).stdout)
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign'); import controller
db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
routes=controller.routing(db,home,{'session_id':'20261123_115030_a92171','task_root':str(REC),'known_session_ids':['20261123_115030_a92171']})
print("controller closure:",json.dumps(controller.closure(st,routes)))
print("review ids:",routes['fully_returned_review_ids'])
db.close()