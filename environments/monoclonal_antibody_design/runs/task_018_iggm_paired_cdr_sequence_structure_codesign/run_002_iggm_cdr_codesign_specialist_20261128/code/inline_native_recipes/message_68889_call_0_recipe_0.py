import sys,json,pathlib,sqlite3
sys.path.insert(0,'.')
import migrate_one as m
from contextlib import closing
CFG=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/controller.json')
cfg=json.loads(CFG.read_text())
V3=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3')
cfg2=dict(cfg);cfg2['task_root']=str(V3)
with closing(sqlite3.connect(f"file:{pathlib.Path(cfg['home'])/'state.db'}?mode=ro",uri=True)) as db:
 db.row_factory=sqlite3.Row
 routes=m.controller.routing(db,pathlib.Path(cfg['home']),cfg2['target'])
 ledger=m.controller.ledger_status(V3)
 print('v3 ledger complete',ledger['completion'])
 print('routes missing',routes.get('missing_return_roles'),'issues',routes.get('issues'))
 print('delivered reviews',routes.get('fully_returned_review_ids'))
 print('CLOSURE',json.dumps(m.controller.closure(ledger,routes))[:2500])
