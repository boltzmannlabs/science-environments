import json, sqlite3, sys
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
l=Ledger(Path.cwd())
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
# For each stale row: build alias payload = exact FRESH delivered row payload but native_run_id removed,
# alias key temporary. Then migrate alias -> fresh native id (absorption: destination exists with identical identity).
for label,fresh,stale in [('bench','sa-1-b54008b4','sa-1-a4ec29c2'),('scout','sa-2-164c0eab','sa-2-d1ae6ee6')]:
    fp=json.loads(db.execute('SELECT payload FROM returns WHERE run_id=?',(fresh,)).fetchone()[0])
    ap=dict(fp); ap.pop('native_run_id',None); ap['run_id']='tmp_alias_'+label
    try:
        imp=l.import_return(ap); exp=identity(ap)
        req={'schema_version':'2.0','alias_run_id':'tmp_alias_'+label,'native_run_id':fresh,
             'expected_payload_sha256':exp,'reason':f'Absorb into fresh delivered receipt {fresh}; retire stale undelivered {stale} via audited re-key; original frozen payload/findings preserved.'}
        res=l.migrate_return_key(req)
        print(label,'import',imp,'migrate',res)
    except Exception as e:
        print(label,'FAILED:',str(e)[:170])
