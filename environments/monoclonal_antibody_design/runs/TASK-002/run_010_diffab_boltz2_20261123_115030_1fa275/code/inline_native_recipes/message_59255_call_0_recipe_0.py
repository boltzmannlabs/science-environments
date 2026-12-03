import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/implementation_backups/controller_resource_wake_20261121T083250Z')
import controller as C
home=Path('/home/boltzmann10/.sci')
root=Path.cwd()
ledger=C.ledger_status(root)
ALL_SESS=['20261123_115030_1fa275','20261123_115504_9e7182','20261123_115823_4cc625','20261124_054559_c28caa','20261124_054924_ef9d8f','20261125_070953_54a194','20261125_071055_0d7602']
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    db.row_factory=sqlite3.Row
    for label,known in [('BASELINE',[ALL_SESS[0]]),('ALL_REAL_SESSIONS',ALL_SESS)]:
        target={'title':'task2_subagent','session_id':'20261123_115030_1fa275','known_session_ids':known,'alias':'task2_subagent'}
        routes=C.routing(db,home,target,None)
        cl=C.closure(ledger,routes)
        print('=====',label,'=====')
        print(' delivered:',routes['delivered_run_ids'])
        print(' missing_return_roles:',routes['missing_return_roles'])
        print(' fully_returned_review_ids:',routes['fully_returned_review_ids'])
        print(' issues:',routes['issues'])
        print(' closure.complete:',cl['complete'])
        print(' closure.reasons:',cl['reasons'])
        print()
