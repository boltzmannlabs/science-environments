import json, subprocess, shutil, hashlib, sqlite3, sys
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py="/home/boltzmann10/anaconda3/bin/python"
dbp=ROOT/".execution/ledger.sqlite3"
bak=ROOT/".execution/ledger.sqlite3.before-return-key-migration-20261125T112101Z"
if not bak.exists():
    shutil.copy2(dbp,bak)
print("backup:",bak.exists(),"sha256:",hashlib.sha256(bak.read_bytes()).hexdigest())

# request (same as tested on scratch)
req={'schema_version':'2.0','alias_run_id':'task5_subagent','native_run_id':'sa-1-c4a5e0e0',
     'expected_payload_sha256':'PLACEHOLDER','reason':'Legacy alias key re-keyed to verified native benchmark-analyst receipt sa-1-c4a5e0e0; completion-push 20261125T112101Z'}
db=sqlite3.connect(f"file:{dbp}?mode=ro",uri=True)
p=json.loads(db.execute("SELECT payload FROM returns WHERE run_id='task5_subagent'").fetchone()[0]); db.close()
req['expected_payload_sha256']=hashlib.sha256(json.dumps(p,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
rp=ROOT/"raw/return_key_migration_request_20261125T112101Z.json"; rp.write_text(json.dumps(req,indent=1))

def run(action,*a): return subprocess.run([Py,Ledger,"--root",str(ROOT),action,*a],capture_output=True,text=True)
def snap():
    st=json.loads(run("status").stdout)
    return st['completion']['results_sha256'],[(s['id'],s['state'],s['updated']) for s in st['stages']],(st['reviews'][0]['native_run_id'] if st.get('reviews') else None)
before=snap()
r=run("migrate-return-key","--file",str(rp))
print("apply:",r.returncode,r.stdout.strip(),r.stderr.strip()[:200])
after=snap()
print("results unchanged:",before[0]==after[0],"| stages unchanged:",before[1]==after[1],"| review unchanged:",before[2]==after[2])
# both closure checks live
cc=json.loads(run("check-complete").stdout); print("ledger check-complete:",json.dumps(cc))
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
home=Path("/home/boltzmann10/.sci")
cfg=json.loads(Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json").read_text())
ndb=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); ndb.row_factory=sqlite3.Row
routes=controller.routing(ndb,home,{'session_id':cfg['target']['session_id'],'task_root':str(ROOT),'known_session_ids':cfg['target']['known_session_ids']})
ld=json.loads(run("status").stdout)
print("native controller closure:",json.dumps(controller.closure(ld,routes)))
ndb.close()