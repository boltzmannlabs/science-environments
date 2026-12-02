import json, subprocess, sqlite3, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(ROOT),a,*x],capture_output=True,text=True)
cc=json.loads(run("check-complete").stdout); print("LEDGER check-complete:",json.dumps(cc))
st=json.loads(run("status").stdout)
sys.path.insert(0,"/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller
home=Path("/home/boltzmann10/.sci")
cfg=json.loads(Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json").read_text())
ndb=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); ndb.row_factory=sqlite3.Row
routes=controller.routing(ndb,home,{'session_id':cfg['target']['session_id'],'task_root':str(ROOT),'known_session_ids':cfg['target']['known_session_ids']})
print("CONTROLLER closure:",json.dumps(controller.closure(st,routes)))
print("delivered roles complete:",routes['missing_return_roles'],"| review chain:",routes['fully_returned_review_ids'])
ndb.close()
print("returns:",[(r['native_run_id'],r['worker']) for r in st['returns']])
print("review:",st['reviews'][0]['native_run_id'],st['reviews'][0]['verdict'],st['reviews'][0]['unresolved_required'])
for rel in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]:
    p=ROOT/rel; print(f"  {rel}: {p.exists()} {hashlib.sha256(p.read_bytes()).hexdigest()[:16]}")
print("recovery report:",(ROOT/'raw/completion_recovery_20261125T112101Z.json').exists())