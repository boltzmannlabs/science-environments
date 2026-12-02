import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
for k in ('sa-0-13eeb670','sa-1-6f7568c3','sa-2-70f8dcf6'):
    p=json.loads(db.execute('SELECT payload FROM returns WHERE run_id=?',(k,)).fetchone()[0])
    print(k,'artifacts:',[(a['path'].split('/')[-1],a['sha256'][:12]) for a in p['artifacts']])
