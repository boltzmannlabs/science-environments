import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
print("meta keys:", [r[0] for r in db.execute("select key from meta")])
print("stages:", db.execute("select count(*) from stages").fetchone()[0])
cols_s=[r[1] for r in db.execute("PRAGMA table_info(stages)")]
for row in db.execute("select * from stages limit 2"):
    d=dict(zip(cols_s,row))
    spec=json.loads(d['spec'])
    print("== stage", d['id'], d['state'], "wf:", spec['workflow'])
    print("op:", spec['operation'], "| tool:", spec['tool'], "| ver:", spec['version'], "| kind:", spec['kind'])
    print("params:", json.dumps(spec.get('parameters'))[:400])
    print("inputs:", json.dumps(spec.get('inputs'))[:250])
    print("outputs:", json.dumps(spec.get('outputs'))[:250])
    print("endpoints:", spec.get('required_endpoints'))
