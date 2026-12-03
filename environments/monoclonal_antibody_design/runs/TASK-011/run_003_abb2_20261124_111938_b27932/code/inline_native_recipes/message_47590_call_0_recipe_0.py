import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
tabs=[r[0] for r in db.execute("select name from sqlite_master where type='table'")]
print(tabs)
row=db.execute("select value from kv where key='plan'").fetchone() if 'kv' in tabs else None
if row:
    p=json.loads(row[0])
    print("plan keys:", list(p.keys()))
    print("endpoint example:", json.dumps(p['endpoints'][0], indent=1)[:500])
    print("stage example:", json.dumps(p['stages'][0], indent=1)[:700])
