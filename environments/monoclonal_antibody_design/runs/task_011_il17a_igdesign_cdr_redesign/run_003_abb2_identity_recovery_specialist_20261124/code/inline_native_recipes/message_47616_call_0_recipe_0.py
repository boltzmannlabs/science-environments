import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
n=db.execute("select count(*) from stages").fetchone()[0]
print("stages:", n)
cols_s=[r[1] for r in db.execute("PRAGMA table_info(stages)")]
for row in db.execute("select * from stages limit 2"):
    d=dict(zip(cols_s,row))
    spec=json.loads(d['spec'])
    print("== stage", d['id'], d['state'])
    print(json.dumps({k:spec[k] for k in ('workflow','operation','tool','version','kind')}, indent=1))
    print("params:", json.dumps(spec.get('parameters'), indent=1)[:300])
    print("inputs:", json.dumps(spec.get('inputs'))[:200])
    print("outputs:", json.dumps(spec.get('outputs'))[:200])
    print("endpoints:", spec.get('required_endpoints'))
