import json, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
pr = json.loads((root/'research/phase_review_run004.json').read_text())
print('readiness_verdict:', pr.get('readiness_verdict'))
print('status:', pr.get('status'), '| schema:', pr.get('schema_version'), '| worker:', pr.get('worker'), '| native:', pr.get('native_run_id'), '| parent:', pr.get('parent_native_run_id'))
print('\nchild_returns:')
for c in pr['child_returns']:
    p = root / c['record_path']
    actual = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'MISSING'
    child = json.loads(p.read_text()) if p.is_file() else {}
    match = 'OK' if actual == c['sha256'] else 'MISMATCH'
    nat = child.get('native_run_id', '<absent>')
    print(f"  {c['worker']:34s} {c['native_run_id']:16s} status={c['status']:9s} sha={match} file_native={nat} native_match={'OK' if nat==c['native_run_id'] else 'DIFFERS'} file_worker={child.get('worker')}")
print('\nblockers:')
for b in pr['blockers']: print('  -', json.dumps(b)[:300])
print('\nnext_action:', pr.get('next_action'))
print('\nhash_verification:', json.dumps(pr.get('hash_verification'), indent=1)[:1500])