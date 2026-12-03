# FULL monoclonal.md §6 contract verification across all 4 workflows
import json, hashlib, csv
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok, fail = [], []
def chk(cond, msg):
    (ok if cond else fail).append(msg)

runs = ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']
# §2/§3: config per run
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['run_id']==r, f'config {r}')
    # §3 field coverage on executed runs
    if c['status'] in ('completed','in_progress'):
        for st in c['stages']:
            for tc in st.get('tool_calls',[]):
                for f in ['call_id','tool','identifier','purpose','source','status']:
                    chk(f in tc, f'{r}/{tc.get("call_id")} has {f}')
                chk('parameters' in tc and 'parameter_descriptions' in tc, f'{r}/{tc["call_id"]} params+desc')
                chk('execution' in tc and ('outputs' in tc or 'output_hashes' in tc), f'{r}/{tc["call_id"]} exec+outputs')
                chk('fallback' in tc, f'{r}/{tc["call_id"]} fallback key')
# §4: two markdown logs per run
for r in runs:
    for f in ['agent_scientist_log.md','execution_summary.md']:
        p = E/'src'/T/r/'logs'/f
        if r in ('run_002_diffab_local','run_003_antibmpnn_native_backbone'):
            continue  # handled below
        chk(p.is_file() and p.stat().st_size>500, f'{r} logs/{f}')
# unexecuted runs: logs dir with planning record (spec: unexecuted runs document planning and non-execution, not invented tool activity)
for r in ['run_002_diffab_local','run_003_antibmpnn_native_backbone']:
    d = E/'src'/T/r/'logs'
    chk((d/'execution_summary.md').is_file(), f'{r} logs/execution_summary.md (planning record)')
# §6: results tree for executed runs
for r in ['run_001_abflow_h3_reconstruction','run_004_abflow_multi_cdr']:
    p = E/'results'/T/r
    for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        chk((p/f).is_file(), f'{r}/ {f}')
    chk(any((p/'structures').iterdir()), f'{r}/structures/ non-empty')
    chk(any((p/'raw').iterdir()), f'{r}/raw/ non-empty')
# planning consistency: 4 designed everywhere
for r in runs:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    n = c['workflow_plan']['designed']
    chk(n==4, f'{r} planning designed=4 (got {n})')
# run.yaml hash agreement
for r in runs:
    y = (E/'src'/T/r/'run.yaml').read_text()
    h = hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest()
    chk(h in y, f'{r} run.yaml config hash matches')
# results counts reconcile
for r,exp in [('run_001_abflow_h3_reconstruction',33),('run_004_abflow_multi_cdr',1)]:
    n = len(list(csv.DictReader(open(E/'results'/T/r/'candidates.csv'))))
    chk(n==exp, f'{r} candidates.csv rows={n} expected {exp}')
print('PASS', len(ok))
print('\n'.join('  '+x for x in ok) if len(fail)==0 else 'FAIL:\n'+'\n'.join(fail))
