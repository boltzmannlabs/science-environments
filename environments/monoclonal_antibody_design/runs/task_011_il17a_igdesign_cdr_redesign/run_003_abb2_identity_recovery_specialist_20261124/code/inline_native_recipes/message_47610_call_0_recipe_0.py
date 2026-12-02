import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
print([r[0] for r in db.execute("select key from meta")])
cols_s=[r[1] for r in db.execute("PRAGMA table_info(stages)")]
row=db.execute("select * from stages limit 1").fetchone()
if row:
    spec=json.loads(row[cols_s.index('spec')])
    print(json.dumps(spec, indent=1)[:1200])
    fp=json.loads(row[cols_s.index('fingerprint')])
    print("fingerprint keys:", list(fp.keys()))
