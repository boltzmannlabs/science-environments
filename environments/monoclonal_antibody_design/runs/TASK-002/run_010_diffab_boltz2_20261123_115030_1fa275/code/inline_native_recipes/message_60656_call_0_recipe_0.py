import sys, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller as C
home=Path('/home/boltzmann10/.sci'); root=Path.cwd(); ledger=C.ledger_status(root)
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    db.row_factory=sqlite3.Row
    r=C.routing(db,home,{'title':'task2_subagent','session_id':'20261123_115030_1fa275','known_session_ids':['20261123_115030_1fa275'],'alias':'task2_subagent'},None)
cl=C.closure(ledger,r)
print('ledger:',ledger['completion']['complete'],'| missing:',r['missing_return_roles'],'| closure:',cl['complete'],cl['reasons'])
