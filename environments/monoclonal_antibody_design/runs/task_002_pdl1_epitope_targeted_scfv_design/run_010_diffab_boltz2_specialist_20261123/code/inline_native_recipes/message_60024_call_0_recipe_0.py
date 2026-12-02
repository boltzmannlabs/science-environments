import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller as C
home=Path('/home/boltzmann10/.sci'); root=Path.cwd()
ledger=C.ledger_status(root)
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    db.row_factory=sqlite3.Row
    target={'title':'task2_subagent','session_id':'20261123_115030_1fa275','known_session_ids':['20261123_115030_1fa275'],'alias':'task2_subagent'}
    r=C.routing(db,home,target,None)
    cl=C.closure(ledger,r)
print('FINAL closure.complete:',cl['complete'])
print('FINAL closure.reasons:',cl['reasons'])
print('missing_return_roles:',r['missing_return_roles'])
print('delivered fresh:',[x for x in ['sa-0-b4dae9d9','sa-1-b54008b4','sa-2-164c0eab'] if x in r['delivered_run_ids']])
print('results_sha:',ledger['completion'].get('results_sha256'))
