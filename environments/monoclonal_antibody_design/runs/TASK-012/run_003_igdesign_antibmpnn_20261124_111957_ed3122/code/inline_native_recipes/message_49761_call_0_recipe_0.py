import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
rows=db.execute("select id,spec from stages").fetchall()
bad=[r[0] for r in rows if any('{root}' in x for x in json.loads(r[1]).get('command',[]))]
print('stages with {root}:',bad)
