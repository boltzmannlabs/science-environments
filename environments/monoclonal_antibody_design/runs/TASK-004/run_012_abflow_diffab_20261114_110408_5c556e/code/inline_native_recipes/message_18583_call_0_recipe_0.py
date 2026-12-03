import json, hashlib, csv
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok, fail = [], []
def chk(c, m): (ok if c else fail).append(m)
runs = ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['run_id']==r and c['status']=='completed', f'config {r} completed')
    for st in c['stages']:
        for tc in st.get('tool_calls',[]):
            for f in ['call_id','tool','identifier','purpose','source','status','selection_reason','parameters','parameter_descriptions','execution','fallback']:
                chk(f in tc, f'{r}/{tc.get("call_id")}/{f}')
    y = (E/'src'/T/r/'run.yaml').read_text()
    h = hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest()
    chk(h in y, f'{r} run.yaml hash')
    for f in ['workflow.md','run.yaml','logs/agent_scientist_log.md','logs/execution_summary.md']:
        chk((E/'src'/T/r/f).is_file(), f'{r} src {f}')
    for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        chk((E/'results'/T/r/f).is_file(), f'{r} results {f}')
    chk(any((E/'results'/T/r/'structures').iterdir()), f'{r} structures/')
    chk(any((E/'results'/T/r/'raw').iterdir()), f'{r} raw/')
    n = len(list(csv.DictReader(open(E/'results'/T/r/'candidates.csv'))))
    chk(n==32 or (r=='run_001_abflow_h3_reconstruction' and n==33) or (r=='run_004_abflow_multi_cdr' and n==1), f'{r} candidate count {n}')
    wp = c['workflow_plan']
    chk(wp.get('selected')==4 and wp.get('executed')==4, f'{r} plan 4/4 (got sel={wp.get("selected")}, exec={wp.get("executed")})')
print(f'PASS {len(ok)} / FAIL {len(fail)}')
if fail: print('\n'.join(sorted(set(fail))[:20]))
