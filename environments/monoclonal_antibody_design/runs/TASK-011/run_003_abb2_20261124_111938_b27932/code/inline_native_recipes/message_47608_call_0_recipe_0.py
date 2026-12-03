import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
t=json.loads(db.execute("select value from meta where key='task'").fetchone()[0])
print("task keys:", list(t.keys()))
p=t.get('plan') or json.loads(db.execute("select value from meta where key='plan'").fetchone()[0]) if True else None
try:
    plan=json.loads(db.execute("select value from meta where key='plan'").fetchone()[0])
    print("plan keys:", list(plan.keys()))
    print("workflow ex:", json.dumps(plan['workflows'][0], indent=1)[:400])
    print("endpoint ex:", json.dumps(plan['endpoints'][0], indent=1)[:400])
    print("stage ex:", json.dumps(plan['stages'][0], indent=1)[:900])
except Exception as e:
    print("no plan key:", e)
