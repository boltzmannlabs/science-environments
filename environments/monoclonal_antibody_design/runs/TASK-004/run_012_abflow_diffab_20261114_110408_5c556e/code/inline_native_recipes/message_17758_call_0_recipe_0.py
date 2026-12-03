import json, hashlib, csv
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok, fail = [], []
def chk(cond, msg):
    (ok if cond else fail).append(msg)
runs = ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['run_id']==r, f'config {r}')
    if c['status'] in ('completed','in_progress'):
        for st in c['stages']:
            for tc in st.get('tool_calls',[]):
                for f in ['call_id','tool','identifier','purpose','source','status','selection_reason']:
                    chk(f in tc, f'{r}/{tc.get("call_id")} has {f}')
                chk('parameters' in tc and 'parameter_descriptions' in tc, f'{r}/{tc["call_id"]} params+desc')
                chk('execution' in tc and ('outputs' in tc or 'output_hashes' in tc), f'{r}/{tc["call_id"]} exec+outputs')
                chk('fallback' in tc, f'{r}/{tc["call_id"]} fallback key')
for r in ['run_001_abflow_h3_reconstruction','run_004_abflow_multi_cdr']:
    for f in ['agent_scientist_log.md','execution_summary.md']:
        p = E/'src'/T/r/'logs'/f
        chk(p.is_file() and p.stat().st_size>500, f'{r} logs/{f}')
for r in ['run_002_diffab_local','run_003_antibmpnn_native_backbone']:
    chk((E/'src'/T/r/'logs/execution_summary.md').is_file(), f'{r} planning record log')
for r in ['run_001_abflow_h3_reconstruction','run_004_abflow_multi_cdr']:
    p = E/'results'/T/r
    for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        chk((p/f).is_file(), f'{r}/ {f}')
    chk(any((p/'structures').iterdir()), f'{r}/structures/ non-empty')
    chk(any((p/'raw').iterdir()), f'{r}/raw/ non-empty')
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['workflow_plan']['designed']==4, f'{r} designed=4')
    y = (E/'src'/T/r/'run.yaml').read_text()
    h = hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest()
    chk(h in y, f'{r} run.yaml hash')
for r,exp in [('run_001_abflow_h3_reconstruction',33),('run_004_abflow_multi_cdr',1)]:
    n = len(list(csv.DictReader(open(E/'results'/T/r/'candidates.csv'))))
    chk(n==exp, f'{r} candidates rows {n}=={exp}')
# cross-tree identity consistency
ids_cfg = {tc['call_id'] for st in json.load(open(E/'configs'/T/'run_001_abflow_h3_reconstruction.json'))['stages'] for tc in st.get('tool_calls',[])}
chk(len(ids_cfg)==9, f'run_001 9 tool calls ({len(ids_cfg)})')
print(f'PASS {len(ok)} / FAIL {len(fail)}')
if fail: print('\n'.join(fail))
