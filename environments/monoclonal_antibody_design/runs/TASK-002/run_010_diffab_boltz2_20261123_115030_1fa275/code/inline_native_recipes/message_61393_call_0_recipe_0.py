import sqlite3,json
db=sqlite3.connect('execution/execution_closure_v2/.execution/ledger.sqlite3')
for sid in ['S01R3-wf1-diffab-local','S02R3-wf1-seq-extract-parentfaithful','S04R-wf1-boltz2-local']:
    r=db.execute('SELECT state,spec FROM stages WHERE id=?',(sid,)).fetchone()
    if r: print(sid,'state',r[0],'kind',json.loads(r[1]).get('kind'))
s=json.load(open('execution/execution_closure_v2/spec_S01R3-wf1-diffab-local.json'))
print('file spec kind:',s.get('kind'))
