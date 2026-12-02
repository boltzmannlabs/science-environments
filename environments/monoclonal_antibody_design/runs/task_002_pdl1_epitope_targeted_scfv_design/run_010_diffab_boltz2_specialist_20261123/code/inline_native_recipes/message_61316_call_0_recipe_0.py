import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
for r in db.execute("SELECT kind,payload FROM events WHERE kind IN ('job_receipt','stage_validated','scheduled','stage_started') ORDER BY rowid"):
    p=json.loads(r['payload'])
    if p.get('stage') in ('S01R3-wf1-diffab-local','S04R-wf1-boltz2-local'):
        print(r['kind'],json.dumps(p)[:200])
