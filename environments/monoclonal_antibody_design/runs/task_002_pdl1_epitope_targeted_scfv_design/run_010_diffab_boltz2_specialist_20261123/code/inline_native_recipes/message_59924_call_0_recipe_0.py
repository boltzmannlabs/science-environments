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
    print('ledger.completion.complete:',ledger['completion']['complete'])
    print('missing_return_roles:',r['missing_return_roles'])
    print('fully_returned_review_ids:',r['fully_returned_review_ids'])
    print('closure.complete:',cl['complete'])
    print('closure.reasons:',cl['reasons'])
