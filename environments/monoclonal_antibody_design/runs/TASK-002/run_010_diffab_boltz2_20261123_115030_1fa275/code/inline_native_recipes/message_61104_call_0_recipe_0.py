import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3'); p=json.loads(db.execute("SELECT value FROM meta WHERE key='plan'").fetchone()[0])
for sid in ['S01-wf1-agcdr','S02-wf1-antibmpnn','S03-wf1-integrity','S04-wf1-boltz2','S05-wf1-metrics','S06-bundle']:
    s=next(x for x in p['stages'] if x['id']==sid)
    print(sid,'outputs:',[o['path'] for o in s['outputs']],'endpoints:',s['required_endpoints'])
