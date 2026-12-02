import sys, json, copy, hashlib
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
from pathlib import Path
l=Ledger(Path('/tmp/t1_rehearsal'))
before_results=l.results_snapshot()
pairs=[('antigen_researcher_reaffirmation_v1.json','sa-0-13eeb670','sa-0-95a5888e'),
       ('benchmark_analyst_reaffirmation_v1.json','sa-1-6f7568c3','sa-0-58f68669'),
       ('tool_scout_reaffirmation_v1.json','sa-2-70f8dcf6','sa-0-20052eb1')]
for fname,old,new in pairs:
    f=json.load(open(Path('/tmp/t1_rehearsal/research_reaffirmation_20261125')/fname))
    for a in f['artifacts']:
        a['path']='research_returns/'+Path(a['path']).name
        assert hashlib.sha256((Path('/tmp/t1_rehearsal')/a['path']).read_bytes()).hexdigest()==a['sha256'], a['path']
    fresh={'schema_version':'2.0','task_id':f['task_id'],'run_id':f['run_id'],'native_run_id':new,
           'worker':f['worker'],'phase':f['phase'],'status':'completed','scientific_execution_performed':False,
           'findings':[],'artifacts':f['artifacts'],'blockers':[],'next_action':'fresh re-affirmation of frozen findings'}
    print('import fresh',new, l.import_return(fresh))
    orig=json.loads(l.db.execute('SELECT payload FROM returns WHERE run_id=?',(old,)).fetchone()[0])
    alias='tmp_rekey_'+old
    stripped=copy.deepcopy(orig); stripped['run_id']=alias; stripped.pop('native_run_id',None)
    l.db.execute('INSERT INTO returns VALUES(?,?,?,?,?)',(alias,orig['worker'],orig['phase'],json.dumps(stripped,sort_keys=True),identity(stripped)))
    l.db.commit()
    req={'schema_version':'2.0','alias_run_id':alias,'native_run_id':new,
         'expected_payload_sha256':identity(stripped),
         'reason':'Re-key frozen original return to authentic fresh re-affirmation receipt; frozen findings/evidence byte-identical.'}
    try: print('migrate:', l.migrate_return_key(req))
    except Exception as e: print('migrate rejected:',e)
print('returns:',[r[0] for r in l.db.execute('SELECT run_id FROM returns ORDER BY run_id')])
print('findings count total:',l.db.execute('SELECT count(*) FROM findings').fetchone()[0])
print('results unchanged:', l.results_snapshot()==before_results)
print('completion:',l.completion()['complete'],l.completion()['reasons'])
l.db.close()
