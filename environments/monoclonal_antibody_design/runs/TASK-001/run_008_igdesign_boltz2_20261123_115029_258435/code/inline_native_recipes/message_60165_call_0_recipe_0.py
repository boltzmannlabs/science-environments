import sys, json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
from pathlib import Path
l=Ledger(Path('/tmp/t1_rehearsal'))
before_results=l.results_snapshot(); before_stages=[(r['id'],r['state']) for r in l.db.execute('SELECT id,state FROM stages')]
migs=[('sa-0-13eeb670','sa-0-95a5888e'),('sa-1-6f7568c3','sa-0-58f68669'),('sa-2-70f8dcf6','sa-0-20052eb1')]
for alias,native in migs:
    p=json.loads(l.db.execute('SELECT payload FROM returns WHERE run_id=?',(alias,)).fetchone()[0])
    req={'schema_version':'2.0','alias_run_id':alias,'native_run_id':native,
         'expected_payload_sha256':identity(p),
         'reason':'Re-key frozen original research return to authentic fresh native re-affirmation receipt (frozen payload/findings byte-identical); original pruned spillover envelope unverifiable by controller.'}
    print(alias,'->',native, l.migrate_return_key(req))
print('results unchanged:', l.results_snapshot()==before_results)
print('stages unchanged:', [(r['id'],r['state']) for r in l.db.execute('SELECT id,state FROM stages')]==before_stages)
print('returns:',[r[0] for r in l.db.execute('SELECT run_id FROM returns ORDER BY run_id')])
print('findings by run:',list(l.db.execute('SELECT run_id,count(*) FROM findings GROUP BY run_id')))
print('check-complete:', l.completion()['complete'], l.completion()['reasons'])
l.db.close()
