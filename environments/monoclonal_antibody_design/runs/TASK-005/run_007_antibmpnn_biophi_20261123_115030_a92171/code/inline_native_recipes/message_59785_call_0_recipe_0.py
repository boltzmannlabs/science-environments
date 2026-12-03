import json, subprocess, shutil, hashlib, sqlite3, sys
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py="/home/boltzmann10/anaconda3/bin/python"
import tempfile
scratch=Path(tempfile.mkdtemp(prefix="task5-ledger-migrate-", dir="/home/boltzmann10/.sci/cache/scratch"))
# Backup full .execution (DB + attempts), copy deliverables needed for artifact checks
shutil.copytree(ROOT/".execution", scratch/".execution")
for rel in ["results","research","inputs","raw"]:
    src=ROOT/rel
    if src.exists(): shutil.copytree(src, scratch/rel, dirs_exist_ok=True)

# Build migration request bound to exact stale payload hash
db=sqlite3.connect(f"file:{ROOT}/.execution/ledger.sqlite3?mode=ro",uri=True)
stale_payload=json.loads(db.execute("SELECT payload FROM returns WHERE run_id='task5_subagent'").fetchone()[0])
db.close()
expected=hashlib.sha256(json.dumps(stale_payload,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
req={'schema_version':'2.0','alias_run_id':'task5_subagent','native_run_id':'sa-1-c4a5e0e0',
     'expected_payload_sha256':expected,
     'reason':'Legacy alias key re-keyed to verified native benchmark-analyst receipt sa-1-c4a5e0e0; controller linkage repair under completion-push 20261125T112101Z'}
rp=scratch/"migration_request.json"; rp.write_text(json.dumps(req,indent=1))

def run(root,action,*args):
    return subprocess.run([Py,Ledger,"--root",str(root),action,*args],capture_output=True,text=True)

# snapshot unchanged items on the scratch copy
def snap(root):
    r=subprocess.run([Py,Ledger,"--root",str(root),"status"],capture_output=True,text=True)
    st=json.loads(r.stdout)
    return {'results_snapshot':st['completion']['results_sha256'],
            'stages':[(s['id'],s['state'],s['updated']) for s in st['stages']],
            'review':st['reviews'][0]['native_run_id'] if st.get('reviews') else None}
before=snap(scratch)
# collision/mismatch guards on scratch: wrong hash must fail, leave DB unchanged
bad=dict(req); bad['expected_payload_sha256']='0'*64
(scratch/"bad.json").write_text(json.dumps(bad))
r=run(scratch,"migrate-return-key","--file",str(scratch/"bad.json"))
print("wrong-hash rc:",r.returncode, r.stdout.strip()[:180])
# apply correct migration on scratch
r=run(scratch,"migrate-return-key","--file",str(rp))
print("migrate rc:",r.returncode, r.stdout.strip())
after=snap(scratch)
print("unchanged results snapshot:", before['results_snapshot']==after['results_snapshot'])
print("unchanged stages:", before['stages']==after['stages'])
print("unchanged review:", before['review']==after['review'])
# idempotent retry
r2=run(scratch,"migrate-return-key","--file",str(rp))
print("idempotent retry:",r2.returncode, r2.stdout.strip())
# closure on scratch (controller read-only)
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
home=Path("/home/boltzmann10/.sci")
cfg=json.loads(Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json").read_text())
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
target={'session_id':cfg['target']['session_id'],'task_root':str(ROOT),'known_session_ids':cfg['target']['known_session_ids']}
routes=controller.routing(db,home,target)
scratch_st=json.loads(run(scratch,"status").stdout)
print("SCRATCH controller closure:", json.dumps(controller.closure(scratch_st,routes)))
db.close()
print("scratch:",scratch)
