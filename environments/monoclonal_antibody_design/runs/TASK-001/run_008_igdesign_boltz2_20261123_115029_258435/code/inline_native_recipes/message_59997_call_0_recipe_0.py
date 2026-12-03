import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
print('returns:')
for k,p in db.execute('SELECT run_id,payload FROM returns ORDER BY run_id'):
    d=json.loads(p); print(' ',k,'| native in payload:',d.get('native_run_id'),'| worker:',d.get('worker'))
print('migration events:')
for (p,) in db.execute("SELECT payload FROM events WHERE kind='return_key_migrated'"):
    d=json.loads(p); print(' ',d.get('alias_run_id'),'->',d.get('native_run_id'))
