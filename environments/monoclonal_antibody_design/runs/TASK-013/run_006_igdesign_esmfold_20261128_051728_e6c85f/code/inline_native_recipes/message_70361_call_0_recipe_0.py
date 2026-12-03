import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'))
home=Path(cfg['home']); db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True)
led=controller.ledger_status(Path(cfg['task_root']))
routes=controller.routing(db,home,cfg['target'])
print("missing_return_roles:",routes['missing_return_roles'])
print("delivered:",routes['delivered_run_ids'])
print("fully_returned_review_ids:",routes['fully_returned_review_ids'])
print("failed_schema_ids:",routes['failed_output_contract_run_ids'])
cl=controller.closure(led,routes)
print("CLOSURE:",json.dumps(cl,indent=1))
print("=== ledger returns ===")
for r in led.get('returns',[]):
    print(r.get('worker'),"| run_id:",r.get('run_id'),"| native:",r.get('native_run_id'),"| phase:",r.get('phase'))
print("=== ledger reviews ===")
for r in led.get('reviews',[]):
    print(r.get('phase'),"| native:",r.get('native_run_id'),"| started:",r.get('started_at'))
print("=== stage updated times ===")
for s in led.get('stages',[]):
    print(s['id'],s['state'],s.get('updated'))
