import sys, json, shutil
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger, identity
from pathlib import Path
l=Ledger(Path('/tmp/t1_rehearsal'))
before_results=l.results_snapshot()
# For each: import fresh reaffirmation under temp alias, then migrate alias -> fresh native.
# But fresh record artifacts point to files outside this root; rebase them into the ledger root first.
import hashlib
SRC=Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/research_returns')
dst=Path('/tmp/t1_rehearsal/research_returns'); dst.mkdir(exist_ok=True)
for f in SRC.glob('*.json'): shutil.copy2(f,dst/f.name)
pairs=[('antigen_researcher_reaffirmation_v1.json','sa-0-13eeb670','sa-0-95a5888e'),
       ('benchmark_analyst_reaffirmation_v1.json','sa-1-6f7568c3','sa-0-58f68669'),
       ('tool_scout_reaffirmation_v1.json','sa-2-70f8dcf6','sa-0-20052eb1')]
for fname,old,new in pairs:
    p=json.load(open(Path('/tmp/t1_rehearsal/research_reaffirmation_20261125')/fname))
    # rebase artifacts to copied files inside root
    for a in p['artifacts']:
        a['path']='research_returns/'+Path(a['path']).name
        assert hashlib.sha256((Path('/tmp/t1_rehearsal')/a['path']).read_bytes()).hexdigest()==a['sha256']
    alias='tmp_reaffirm_'+new
    p['run_id']=alias
    print('import',alias,l.import_return(p))
    req={'schema_version':'2.0','alias_run_id':alias,'native_run_id':new,
         'expected_payload_sha256':identity(json.loads(l.db.execute('SELECT payload FROM returns WHERE run_id=?',(alias,)).fetchone()[0])),
         'reason':'Authentic fresh re-affirmation of frozen research findings; original envelope pruned.'}
    # payload now has native_run_id=new already -> migrate would reject; check
    try:
        print('migrate:', l.migrate_return_key(req))
    except Exception as e:
        print('migrate rejected:',e)
print('returns:',[r[0] for r in l.db.execute('SELECT run_id FROM returns ORDER BY run_id')])
l.db.close()
