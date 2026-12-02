import json
# check: original stale rows have findings with full decisions; fresh rows have none
import sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
for key in ['sa-1-a4ec29c2','sa-2-d1ae6ee6','sa-1-b54008b4','sa-2-164c0eab']:
    p=json.loads(db.execute('SELECT payload FROM returns WHERE run_id=?',(key,)).fetchone()[0])
    print(key,'findings in payload:',len(p.get('findings',[])))
