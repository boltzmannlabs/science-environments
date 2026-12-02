import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
for key,p in db.execute('SELECT run_id,payload FROM returns'):
    d=json.loads(p); absn=sum(1 for a in d.get('artifacts',[]) if a['path'].startswith('/'))
    print(key,'artifacts',len(d.get('artifacts',[])),'absolute',absn)
