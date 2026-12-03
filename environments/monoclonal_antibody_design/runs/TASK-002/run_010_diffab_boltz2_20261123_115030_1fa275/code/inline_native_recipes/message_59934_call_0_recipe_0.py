import json, sqlite3, sys, shutil, tempfile
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
base=Path(tempfile.mkdtemp(dir='/home/boltzmann10/.sci/cache/scratch'))
(base/'.execution').mkdir()
shutil.copy('.execution/ledger.sqlite3',base/'.execution/ledger.sqlite3')
l=Ledger(base)
db=sqlite3.connect(base/'.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
for label,real,native in [('bench','sa-1-a4ec29c2','sa-1-b54008b4'),('scout','sa-2-d1ae6ee6','sa-2-164c0eab')]:
    row=db.execute('SELECT payload FROM returns WHERE run_id=?',(real,)).fetchone()
    p=json.loads(row['payload'])
    # findings would collide; drop them (they stay on original return) and native key
    p['findings']=[]
    p.pop('native_run_id',None)
    p['run_id']='zz_alias_'+label
    try:
        r=l.import_return(p)
        print(label,'alias import ->',r)
        # now migrate to native
        exp=identity(p)
        req={'schema_version':'2.0','alias_run_id':'zz_alias_'+label,'native_run_id':native,
             'expected_payload_sha256':exp,'reason':'test simulation'}
        print(label,'migrate ->',l.migrate_return_key(req))
    except Exception as e:
        print(label,'FAILED:',str(e)[:140])
