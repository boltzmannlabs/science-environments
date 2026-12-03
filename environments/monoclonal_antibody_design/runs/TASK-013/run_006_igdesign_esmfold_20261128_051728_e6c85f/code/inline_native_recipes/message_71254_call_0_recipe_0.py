import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller
cfg=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'))
home=Path(cfg['home']); db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True)
led=controller.ledger_status(Path(cfg['task_root']))
routes=controller.routing(db,home,cfg['target'])
cl=controller.closure(led,routes)
print("LEDGER check-complete:",led['completion'])
print("ROUTING missing roles:",routes['missing_return_roles'])
print("ROUTING fully returned reviews:",routes['fully_returned_review_ids'])
print("CONTROLLER CLOSURE:",json.dumps(cl,indent=1))
# also check all return keys verified
by_run={r['run_id']:r for r in routes['edges']}
for rec in led.get('returns',[]):
    rid=rec.get('native_run_id') or rec.get('run_id')
    print("RETURN",rec['worker'],rid,"verified?",rid in routes['delivered_run_ids'] and by_run.get(rid,{}).get('specialist')==rec['worker'])
