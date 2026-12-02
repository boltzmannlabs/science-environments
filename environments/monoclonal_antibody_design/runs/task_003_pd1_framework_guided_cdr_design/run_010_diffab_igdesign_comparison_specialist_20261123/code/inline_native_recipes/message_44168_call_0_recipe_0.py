import json, hashlib, csv
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
p = root/'research/result_review_run004.json'
raw = p.read_bytes()
rec = json.loads(raw)
print('sha256:', hashlib.sha256(raw).hexdigest())
print('worker:', rec.get('worker'), '| run_id:', rec.get('run_id'), '| phase:', rec.get('phase'))
print('verdict:', rec.get('verdict'), '| unresolved_required:', rec.get('unresolved_required'), '| blockers:', rec.get('blockers'))
print('plan_sha256:', rec.get('plan_sha256'))
print('results_sha256:', rec.get('results_sha256'))
print('scientific_execution_performed:', rec.get('scientific_execution_performed'))
print('n artifacts:', len(rec.get('artifacts', [])), '| n findings:', len(rec.get('findings', [])))
# verify every artifact hash on disk
bad = []
for a in rec.get('artifacts', []):
    ap = root/a['path']
    if not ap.is_file() or hashlib.sha256(ap.read_bytes()).hexdigest() != a['sha256']:
        bad.append(a['path'])
print('artifact hash mismatches:', bad or 'NONE')
# independently re-verify REFINE-05 (7/8 claim)
rows = {r['candidate_id']: r for r in csv.DictReader(open(root/'runs/EVAL/ev_refine_scores_v2.csv'))}
h = float(rows['comparator_H965']['best_iptm_15'])
sl = [r['candidate_id'] for r in csv.DictReader(open(root/'pd1_results/shortlist.csv'))]
above = [c for c in sl if float(rows[c]['best_iptm_15']) > h]
print(f'REFINE-05 recheck: H965={h}; above={len(above)}/8; below={[c for c in sl if c not in above]} (w3_diffab_010={rows["w3_diffab_010"]["best_iptm_15"]})')
# independently re-verify HIST-09 (path transposition)
brows = list(csv.DictReader(open(root/'pd1_results/benchmark_comparison.csv')))
hist = [r for r in brows if r['record_class']=='historical_context']
for r in hist:
    if 'scienece' in r['source_locator']: print('HIST-09 confirmed: transposed path in row:', r['record_id'], '|', r['source_locator'][:120])
# current ledger snapshot unchanged?
import subprocess
out = subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(root),'check-complete'],capture_output=True,text=True).stdout
d = json.loads(out)
print('current results_sha256:', d['results_sha256'])
print('snapshot matches review quote:', d['results_sha256'] == rec.get('results_sha256'))