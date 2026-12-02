import sqlite3, json, sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import identity
db=sqlite3.connect('.execution/ledger.sqlite3')
for key in ('sa-0-13eeb670','sa-1-6f7568c3','sa-2-70f8dcf6'):
    p=db.execute('SELECT payload FROM returns WHERE run_id=?',(key,)).fetchone()[0]
    d=json.loads(p)
    print(key, d['worker'], 'findings:',len(d['findings']), 'payload_sha256:',identity(d))
    print('  finding_ids:',[f['finding_id'] for f in d['findings']][:5],'...')
