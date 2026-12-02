import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'))
home=Path(cfg['home']); db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True)
r=controller.routing(db,home,cfg['target'])
for rid in ['sa-0-d91a91f4','sa-0-55e0b445','sa-0-8d26dda3','sa-0-41d1507e']:
    print(rid,"delivered?",rid in r['delivered_run_ids'])
print("fully_returned_review_ids:",r['fully_returned_review_ids'])
print("missing_roles:",r['missing_return_roles'])
