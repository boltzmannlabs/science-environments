import sqlite3,json
db=sqlite3.connect('execution/execution_closure_v2/.execution/ledger.sqlite3')
rows=list(db.execute('SELECT run_id,worker FROM returns ORDER BY run_id'))
print('v2 returns so far:',rows)
orig=json.load(open('execution/execution_closure_v2/import_return_sa-1-b54008b4.json'))
print('file native_run_id:',orig.get('native_run_id'))
