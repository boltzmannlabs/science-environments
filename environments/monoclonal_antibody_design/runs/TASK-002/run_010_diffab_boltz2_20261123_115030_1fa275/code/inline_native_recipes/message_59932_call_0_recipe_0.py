import json, sqlite3, tempfile, sys, shutil, os
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
# Simulate on a temp copy of the ledger to validate before touching the real one
tmp=tempfile.mktemp(suffix='.sqlite3',dir='/home/boltzmann10/.sci/cache/scratch')
shutil.copy('.execution/ledger.sqlite3',tmp)
from ledger import Ledger, identity
l=Ledger(tmp)
# Does import_return accept an alias payload with worker/phase/artifacts but native_run_id removed?
db=sqlite3.connect(tmp); db.row_factory=sqlite3.Row
for alias,native in [('zz_alias_bench','sa-1-b54008b4'),('zz_alias_scout','sa-2-164c0eab')]:
    old=alias.split('_')[-1]
    real={'bench':'sa-1-a4ec29c2','scout':'sa-2-d1ae6ee6'}[old]
    row=db.execute('SELECT payload FROM returns WHERE run_id=?',(real,)).fetchone()
    p=json.loads(row['payload'])
    p.pop('native_run_id',None)
    p['run_id']='task2_subagent_research_20261123'
    try:
        print(old,'import alias without native id ->',l.import_return(p))
    except Exception as e:
        print(old,'import FAILED:',str(e)[:120])
