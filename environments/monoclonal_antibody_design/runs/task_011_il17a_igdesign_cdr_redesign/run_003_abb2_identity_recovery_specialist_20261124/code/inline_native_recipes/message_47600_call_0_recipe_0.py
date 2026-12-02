import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
cols=[r[1] for r in db.execute("PRAGMA table_info(meta)")]
print("meta cols:", cols)
for r in db.execute("select * from meta"):
    d = dict(zip(cols, r))
    for k,v in d.items():
        if v and len(str(v))>50: print(k, "=", str(v)[:200])
        elif v: print(k,"=",v)
    break
cols_s=[r[1] for r in db.execute("PRAGMA table_info(stages)")]
print("stage cols:", cols_s)
row=db.execute("select * from stages limit 1").fetchone()
if row: print(json.dumps(json.loads(row[cols_s.index('spec')]),indent=1)[:800])
