import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
for r in db.execute("SELECT kind,payload FROM events WHERE kind IN ('results_invalidated','canonical_outputs_archived','stage_replaced') ORDER BY rowid"):
    p=json.loads(r['payload'])
    if 'S06' in json.dumps(p): print(r['kind'],json.dumps(p)[:400])
