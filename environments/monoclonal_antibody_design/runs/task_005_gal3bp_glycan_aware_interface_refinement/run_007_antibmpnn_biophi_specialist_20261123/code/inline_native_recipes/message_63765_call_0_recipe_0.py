import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
db=__import__('sqlite3').connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True)
pay=json.loads(db.execute("SELECT payload FROM returns WHERE run_id='task5_recovery_20261126'").fetchone()[0]); db.close()
expected=hashlib.sha256(json.dumps(pay,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
req={'schema_version':'2.0','alias_run_id':'task5_recovery_20261126','native_run_id':'sa-0-2d884b90',
     'expected_payload_sha256':expected,'reason':'Re-key preflight reviewer return from shared recovery label to verified native leaf sa-0-2d884b90; controller linkage repair'}
rp=REC/'research/migrate_preflight_key.json'; rp.write_text(json.dumps(req,indent=1))
r=run('migrate-return-key','--file',str(rp)); print("migrate:",r.returncode,r.stdout.strip())
st=json.loads(run('status').stdout)
import sys; sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
home=Path('/home/boltzmann10/.sci')
ndb=__import__('sqlite3').connect(f'file:{home}/state.db?mode=ro',uri=True); ndb.row_factory=__import__('sqlite3').Row
target={'session_id':'20261123_115030_a92171','task_root':str(REC),'known_session_ids':['20261123_115030_a92171']}
routes=controller.routing(ndb,home,target)
print("controller closure:",json.dumps(controller.closure(st,routes)))
ndb.close()