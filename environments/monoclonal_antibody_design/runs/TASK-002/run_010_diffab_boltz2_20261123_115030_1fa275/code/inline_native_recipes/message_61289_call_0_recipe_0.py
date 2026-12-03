import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
dec={r[0] for r in db.execute('SELECT id FROM findings')}
imp=set()
for (p,) in db.execute('SELECT payload FROM returns'):
    for f in json.loads(p).get('findings',[]): imp.add(f['finding_id'])
print('decision findings:',len(dec))
print('importable finding IDs:',len(imp))
print('decision findings NOT importable:',sorted(dec-imp)[:30])
