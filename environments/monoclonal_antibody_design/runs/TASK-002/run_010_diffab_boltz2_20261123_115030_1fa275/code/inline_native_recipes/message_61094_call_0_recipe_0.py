import sqlite3,json,hashlib
db=sqlite3.connect('.execution/ledger.sqlite3')
for sid in ['S01R3-wf1-diffab-local','S02R3-wf1-seq-extract-parentfaithful','S04R-wf1-boltz2-local','S06R-bundle-reviewcorrected']:
    s=json.loads(db.execute('SELECT spec FROM stages WHERE id=?',(sid,)).fetchone()[0])
    print(sid,'| keys',sorted(s.keys()),'| outputs',len(s.get('outputs',[])))
