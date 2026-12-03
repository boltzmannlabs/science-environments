import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
for sid in ['S01R-wf1-diffab-local','S01R2-wf1-diffab-local','S01R3-wf1-diffab-local','S02R3-wf1-seq-extract-parentfaithful','S04R-wf1-boltz2-local']:
    s=json.loads(db.execute('SELECT spec FROM stages WHERE id=?',(sid,)).fetchone()[0])
    print('===',sid)
    print(' inputs:',json.dumps(s.get('inputs'))[:300])
    print(' outputs:',[o['path'] for o in s.get('outputs',[])])
