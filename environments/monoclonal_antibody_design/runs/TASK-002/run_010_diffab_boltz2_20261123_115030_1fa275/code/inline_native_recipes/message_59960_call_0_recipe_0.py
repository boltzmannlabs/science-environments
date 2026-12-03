import json, sqlite3, sys, shutil, tempfile, os
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
# temp task root with relative artifacts so path guard passes
base=Path(tempfile.mkdtemp(dir='/home/boltzmann10/.sci/cache/scratch'))
(base/'.execution').mkdir()
shutil.copy('.execution/ledger.sqlite3',base/'.execution/ledger.sqlite3')
os.chdir(base)
l=Ledger(base)
db=sqlite3.connect(base/'.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
for label,real,native in [('bench','sa-1-a4ec29c2','sa-1-b54008b4'),('scout','sa-2-d1ae6ee6','sa-2-164c0eab')]:
    row=db.execute('SELECT payload,payload FROM returns WHERE run_id=?',(real,)).fetchone()
    p=json.loads(row[0])
    p.pop('native_run_id',None); p['findings']=[]; p['artifacts']=[]
    p['run_id']='alias_'+label
    try:
        imp=l.import_return(p)
        exp=identity(p)
        req={'schema_version':'2.0','alias_run_id':'alias_'+label,'native_run_id':native,
             'expected_payload_sha256':exp,'reason':'simulation'}
        res=l.migrate_return_key(req)
        print(label,'import',imp,'migrate',res)
    except Exception as e:
        print(label,'FAILED:',str(e)[:160])
