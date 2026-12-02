import json, hashlib
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
RUN4 = 'run_004_abflow_multi_cdr'
p4 = E/'configs'/T/f'{RUN4}.json'
c = json.load(open(p4))
SR = {
 'mc1': 'reuse of run_001 S1 artifacts (identical inputs; no re-execution needed)',
 'mc2': 'authors Table-2 all-CDR checkpoint — only benchmark-referenced route for this declared track',
 'mc3': 'freeze-before-score contract (same rule as run_001)',
 'mc4': 'authors evaluator — same scoring path as run_001 for cross-run consistency',
 'mc5': 'reproducible per-run packaging',
}
for st in c['stages']:
    for tc in st.get('tool_calls',[]):
        if tc['call_id'] in SR:
            tc['selection_reason'] = SR[tc['call_id']]
p4.write_text(json.dumps(c, indent=2)+'\n')
y = E/'src'/T/RUN4/'run.yaml'
yt = y.read_text()
old = yt.split('sha256: ')[1].split('\n')[0]
y.write_text(yt.replace(old, hashlib.sha256(p4.read_bytes()).hexdigest()))
# final full re-verify
import csv
ok, fail = [], []
runs = ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']
for r in runs:
    cc = json.load(open(E/'configs'/T/f'{r}.json'))
    if cc['status'] in ('completed','in_progress'):
        for st in cc['stages']:
            for tc in st.get('tool_calls',[]):
                for f in ['call_id','tool','identifier','purpose','source','status','selection_reason','parameters','parameter_descriptions','execution','fallback']:
                    (ok if f in tc else fail).append(f'{r}/{tc.get("call_id")}/{f}')
    y = (E/'src'/T/r/'run.yaml').read_text()
    h = hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest()
    (ok if h in y else fail).append(f'{r} run.yaml hash')
print(f'PASS {len(ok)} / FAIL {len(fail)}')
if fail: print('\n'.join(sorted(set(fail))))
