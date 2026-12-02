# runner executes command verbatim with cwd=task root; fix {root} placeholders to real paths
import json
p='plan_run001_v1.json'  # NOTE: plan is frozen in ledger; check whether frozen spec still has {root}
plan=json.load(open(p))
import sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
row=db.execute("select value from meta where key='plan'").fetchone()
frozen=json.loads(row[0])
n=0
for s in frozen['stages']:
    c=s.get('command')
    if c and any('{root}' in x for x in c):
        n+=1
print('frozen stages with {root} placeholder:',n)
