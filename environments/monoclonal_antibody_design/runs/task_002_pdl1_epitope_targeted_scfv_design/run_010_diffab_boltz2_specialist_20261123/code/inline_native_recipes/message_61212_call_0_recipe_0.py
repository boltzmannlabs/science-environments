import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3')
root='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent'
for sid in ['S01R-wf1-diffab-local','S02R3-wf1-seq-extract-parentfaithful','S04R-wf1-boltz2-local','S06R-bundle-reviewcorrected']:
    s=json.loads(db.execute('SELECT spec FROM stages WHERE id=?',(sid,)).fetchone()[0])
    abs=[]
    def walk(o,path=''):
        if isinstance(o,dict):
            for k,v in o.items(): walk(v,path+'/'+k)
        elif isinstance(o,list):
            for i,v in enumerate(o): walk(v,path+f'/{i}')
        elif isinstance(o,str) and o.startswith('/'):
            abs.append((path,o[:100]))
    walk(s)
    print('===',sid,'absolute strings:')
    for p,v in abs[:10]: print('  ',p,'=',v)
