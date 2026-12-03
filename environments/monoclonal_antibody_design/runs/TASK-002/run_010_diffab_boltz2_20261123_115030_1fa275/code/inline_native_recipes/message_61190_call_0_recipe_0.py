import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
for sid in ['S00-verify-inputs','S03-wf1-integrity','S06R-bundle-reviewcorrected']:
    s=json.loads(db.execute('SELECT spec FROM stages WHERE id=?',(sid,)).fetchone()[0])
    ev=json.loads(db.execute('SELECT evidence FROM stages WHERE id=?',(sid,)).fetchone()[0])
    print(sid,'\n  spec outputs:',[o['path'] for o in s['outputs']])
    print('  ev artifacts:',[a['path'].split('/')[-1] for a in ev['artifacts']])
