import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
for sid in ['S01-wf1-agcdr','S01R-wf1-diffab-local','S01R2-wf1-diffab-local','S01R3-wf1-diffab-local','S02-wf1-antibmpnn','S02R-wf1-diffab-seq-extract','S02R2-wf1-seq-extract-parentfaithful','S02R3-wf1-seq-extract-parentfaithful','S04-wf1-boltz2','S04R-wf1-boltz2-local','S06-bundle','S06R-bundle-reviewcorrected']:
    r=db.execute('SELECT spec,state,superseded_by FROM stages WHERE id=?',(sid,)).fetchone()
    if not r: print(sid,'NOT IN DB'); continue
    s=json.loads(r['spec'])
    print(sid,'| kind',s.get('kind'),'| state',r['state'],'| sup',r['superseded_by'],'| deps',s.get('depends_on'))
