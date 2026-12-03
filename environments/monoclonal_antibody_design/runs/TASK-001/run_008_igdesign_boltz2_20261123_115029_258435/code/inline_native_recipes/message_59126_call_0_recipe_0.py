import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
import controller
import native_helpers as native

HOME = Path('/home/boltzmann10/.sci')
cfg = json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task1_subagent/controller.json'))
target = dict(cfg['target'])

def probe(label, target):
    fam = native.families(HOME, [target])[target['session_id']]
    print(f'--- {label} ({len(fam)} family runs) ---')
    for r in sorted(fam, key=lambda x: x['run_id']):
        print(' ', r['run_id'], r['specialist'], '| parent:', r.get('parent_run_id'), '| p_session:', r.get('parent_session_id'))
    with __import__('sqlite3').connect(f'file:{HOME}/state.db?mode=ro', uri=True) as db:
        routes = controller.routing(db, HOME, target)
    print('  delivered:', routes['delivered_run_ids'])
    print('  missing roles:', routes['missing_return_roles'])
    print('  fully_returned_review_ids:', routes['fully_returned_review_ids'])
    print('  issues:', routes['issues'])
    return routes

r1 = probe('CURRENT', target)
# candidate: add the two real research sessions (root dispatch parent + leaf parent)
cand = dict(target)
cand['known_session_ids'] = list(dict.fromkeys(target.get('known_session_ids', []) + [
    '20261123_115939_efe0a8',   # parent session of research roots (sa-0-4ddc0e8f / sa-0-a5c08434)
]))
r2 = probe('WITH research parent session', cand)
print('LEDGER closure probe:')
import subprocess
res = subprocess.run([sys.executable, '/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py',
    '--root', cfg['task_root'], 'status'], capture_output=True, text=True)
ledger = json.loads(res.stdout)
print(' ledger complete:', ledger['completion']['complete'])
print(' controller.closure(current):', controller.closure(ledger, r1))
print(' controller.closure(candidate):', controller.closure(ledger, r2))
