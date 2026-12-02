import json, sqlite3, sys
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
sys.path.insert(0, "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign")
import controller, native_helpers as native

home = "/home/boltzmann10/.sci"
db = sqlite3.connect(f"file:{home}/state.db?mode=ro", uri=True)
db.row_factory = sqlite3.Row

target = {'session_id':'20261123_115030_a92171', 'task_root':str(ROOT), 'known_session_ids':[]}
family = native.families(home, [target])[target['session_id']]
print("family size:", len(family))
# show the newest runs (by started_at) including fresh review chain
recent = sorted(family, key=lambda r: float(r.get('started_at') or 0))[-12:]
for r in recent:
    print(f"  {r['run_id']} | {r.get('specialist')} | status={r.get('status')} | parent={r.get('parent_run_id')} | started={r.get('started_at')}")

routes = controller.routing(db, home, target)
print("\nfresh leaf sa-0-fc81c814 in family?", any(r['run_id']=='sa-0-fc81c814' for r in family))
print("fresh leaf in delivered_run_ids?", 'sa-0-fc81c814' in routes['delivered_run_ids'])
print("fresh entry sa-0-67ba912d in delivered?", 'sa-0-67ba912d' in routes['delivered_run_ids'])
print("coordinator sa-0-c5e708b8 in delivered?", 'sa-0-c5e708b8' in routes['delivered_run_ids'])
print("delivered_run_ids:", routes['delivered_run_ids'])
print("fully_returned_review_ids:", routes['fully_returned_review_ids'])
print("missing_return_roles:", routes['missing_return_roles'])
print("issues:", routes['issues'])
db.close()