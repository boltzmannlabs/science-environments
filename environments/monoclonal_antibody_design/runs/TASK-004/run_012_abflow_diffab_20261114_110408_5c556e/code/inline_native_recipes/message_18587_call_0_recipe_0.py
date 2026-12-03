# final complete verification pass (all sections)
import json, hashlib, csv
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok, fail = 0, []
def chk(c, m):
    global ok
    if c: ok += 1
    else: fail.append(m)
runs = ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['status']=='completed', f'{r} status')
    for st in c['stages']:
        for tc in st.get('tool_calls',[]):
            for f in ['call_id','tool','identifier','purpose','source','status','selection_reason','parameters','parameter_descriptions','execution','fallback']:
                chk(f in tc, f'{r}/{tc.get("call_id")}/{f}')
    y = (E/'src'/T/r/'run.yaml').read_text()
    chk(hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest() in y, f'{r} yaml')
    for f in ['workflow.md','logs/agent_scientist_log.md','logs/execution_summary.md']:
        chk((E/'src'/T/r/f).is_file(), f'{r} {f}')
    for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        chk((E/'results'/T/r/f).is_file(), f'{r} results/{f}')
    chk(any((E/'results'/T/r/'structures').iterdir()) and any((E/'results'/T/r/'raw').iterdir()), f'{r} structures+raw')
    wp = c['workflow_plan']
    chk(wp.get('selected')==4 and wp.get('executed')==4, f'{r} plan')
print(f'FINAL: PASS {ok} / FAIL {len(fail)}')
if fail: print('\n'.join(fail))
