import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3')
for key,payload in db.execute("SELECT run_id,payload FROM returns ORDER BY run_id"):
    d=json.loads(payload)
    print('KEY:',key,'| payload.run_id:',d.get('run_id'),'| payload.native_run_id:',d.get('native_run_id'),'| worker:',d.get('worker'),'| phase:',d.get('phase'))
