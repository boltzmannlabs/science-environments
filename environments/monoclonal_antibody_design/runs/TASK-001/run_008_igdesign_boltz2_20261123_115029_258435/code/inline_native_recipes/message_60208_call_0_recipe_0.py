import sqlite3,json
d=sqlite3.connect('.execution/ledger.sqlite3')
plan=json.loads(d.execute("SELECT value FROM meta WHERE key='plan'").fetchone()[0])
print('stages in plan:',[s['id'] for s in plan['stages']])
print('blocked stages in ledger still have superseded_by:',list(d.execute("SELECT id,superseded_by,state FROM stages WHERE superseded_by IS NOT NULL")))
print('review phase/native:',json.loads(d.execute("SELECT value FROM meta WHERE key='review'").fetchone()[0])['phase'])
