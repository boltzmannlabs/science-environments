import json, subprocess, shutil, hashlib, sqlite3, sys, tempfile
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py="/home/boltzmann10/anaconda3/bin/python"
scratch=Path(tempfile.mkdtemp(prefix="task5-ledger-migrate2-", dir="/home/boltzmann10/.sci/cache/scratch"))
shutil.copytree(ROOT/".execution", scratch/".execution")
for rel in ["results","research","inputs","raw"]:
    src=ROOT/rel
    if src.exists(): shutil.copytree(src, scratch/rel, dirs_exist_ok=True)
db=sqlite3.connect(f"file:{ROOT}/.execution/ledger.sqlite3?mode=ro",uri=True)
stale_payload=json.loads(db.execute("SELECT payload FROM returns WHERE run_id='task5_subagent'").fetchone()[0]); db.close()
expected=hashlib.sha256(json.dumps(stale_payload,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
req={'schema_version':'2.0','alias_run_id':'task5_subagent','native_run_id':'sa-1-c4a5e0e0',
     'expected_payload_sha256':expected,'reason':'Legacy alias key re-keyed to verified native benchmark-analyst receipt sa-1-c4a5e0e0; completion-push 20261125T112101Z'}
(scratch/"m.json").write_text(json.dumps(req))
def run(root,action,*a): return subprocess.run([Py,Ledger,"--root",str(root),action,*a],capture_output=True,text=True)
def snap(root):
    st=json.loads(run(root,"status").stdout)
    return st['completion']['results_sha256'],[(s['id'],s['state'],s['updated']) for s in st['stages']],(st['reviews'][0]['native_run_id'] if st.get('reviews') else None)
before=snap(scratch)
r=run(scratch,"migrate-return-key","--file",str(scratch/"m.json"))
print("migrate:",r.returncode,r.stdout.strip())
after=snap(scratch)
print("results snapshot unchanged:",before[0]==after[0],"| stages unchanged:",before[1]==after[1],"| review unchanged:",before[2]==after[2])
r2=run(scratch,"migrate-return-key","--file",str(scratch/"m.json"))
print("idempotent retry:",r2.returncode,r2.stdout.strip())
# verify rows/findings/audit
sdb=sqlite3.connect(f"file:{scratch}/.execution/ledger.sqlite3?mode=ro",uri=True)
print("returns:",[(x[0],x[1]) for x in sdb.execute('SELECT run_id,worker FROM returns ORDER BY run_id')])
print("findings:",[(x[0],x[1]) for x in sdb.execute('SELECT id,run_id FROM findings ORDER BY id')])
print("audit events:",[x[0] for x in sdb.execute("SELECT kind FROM events WHERE kind='return_key_migrated'")])
sdb.close()
# controller closure on scratch
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
home=Path("/home/boltzmann10/.sci")
cfg=json.loads(Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json").read_text())
ndb=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); ndb.row_factory=sqlite3.Row
routes=controller.routing(ndb,home,{'session_id':cfg['target']['session_id'],'task_root':str(ROOT),'known_session_ids':cfg['target']['known_session_ids']})
scratch_st=json.loads(run(scratch,"status").stdout)
print("SCRATCH controller closure:",json.dumps(controller.closure(scratch_st,routes)))
ndb.close(); print("scratch:",scratch)