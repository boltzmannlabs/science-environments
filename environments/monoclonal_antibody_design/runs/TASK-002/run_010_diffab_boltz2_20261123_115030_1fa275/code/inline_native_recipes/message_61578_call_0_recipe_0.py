import sys,sqlite3,json
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller as C
home=Path('/home/boltzmann10/.sci')
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    db.row_factory=sqlite3.Row
    r=C.routing(db,home,{'title':'task2_subagent','session_id':'20261123_115030_1fa275','known_session_ids':['20261123_115030_1fa275'],'alias':'task2_subagent'},None)
print('fresh review in fully_returned_review_ids:', 'sa-0-bb8087bb' in r['fully_returned_review_ids'])
print('all fully returned:',r['fully_returned_review_ids'])
# started_at vs last validation
d=json.loads((home/'subagent-runs/sa-0-bb8087bb.json').read_text())
print('review started_at:',d.get('started_at'))
import sqlite3 as s2
ldb=s2.connect('execution/execution_closure_v2/.execution/ledger.sqlite3')
mx=max(x[0] for x in ldb.execute("SELECT updated FROM stages WHERE state='completed' AND superseded_by IS NULL"))
print('last validation updated:',mx,'-> review after validation:',d.get('started_at',0)>=mx)
