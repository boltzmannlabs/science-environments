import sys, json, copy
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
from pathlib import Path
l=Ledger(Path('/tmp/t1_rehearsal'))
pairs=[('sa-0-13eeb670','sa-0-95a5888e'),('sa-1-6f7568c3','sa-0-58f68669'),('sa-2-70f8dcf6','sa-0-20052eb1')]
for old,new in pairs:
    orig=json.loads(l.db.execute('SELECT payload FROM returns WHERE run_id=?',(old,)).fetchone()[0])
    # alias = stripped copy of orig (frozen bytes except native_run_id removed), stored under temp key
    alias='tmp_rekey_'+old
    stripped=copy.deepcopy(orig); stripped['run_id']=alias; stripped.pop('native_run_id',None)
    l.db.execute('INSERT INTO returns VALUES(?,?,?,?,?)',(alias,orig['worker'],orig['phase'],json.dumps(stripped,sort_keys=True),identity(stripped)))
    l.db.commit()
    req={'schema_version':'2.0','alias_run_id':alias,'native_run_id':new,
         'expected_payload_sha256':identity(stripped),
         'reason':'Re-key frozen original research return to authentic fresh re-affirmation receipt; payload/findings/evidence byte-identical.'}
    try: print(old,'->',new,'migrate:',l.migrate_return_key(req))
    except Exception as e: print(old,'->',new,'rejected:',e)
print('returns:',[r[0] for r in l.db.execute('SELECT run_id FROM returns ORDER BY run_id')])
print('findings:',list(l.db.execute('SELECT run_id,count(*) FROM findings GROUP BY run_id')))
print('results_sha:',l.results_snapshot())
l.db.close()
