# END-TO-END final verification: configs + src + results + bundle integrity
import json, hashlib, csv
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok, fail = 0, []
def chk(c, m):
    global ok
    if c: ok += 1
    else: fail.append(m)

# 1. all four run configs complete with full field sets
for r in ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    chk(c['status']=='completed', f'{r} status')
    chk(c['workflow_plan'].get('selected')==4 and c['workflow_plan'].get('executed')==4, f'{r} plan 4/4')
    for st in c['stages']:
        for tc in st.get('tool_calls',[]):
            for f in ['call_id','tool','identifier','purpose','source','status','selection_reason','parameters','parameter_descriptions','execution','fallback']:
                chk(f in tc, f'{r}/{tc.get("call_id")}/{f}')
    y = (E/'src'/T/r/'run.yaml').read_text()
    chk(hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest() in y, f'{r} run.yaml hash')
    for f in ['workflow.md','logs/agent_scientist_log.md','logs/execution_summary.md']:
        chk((E/'src'/T/r/f).is_file(), f'{r} src/{f}')
    for f in ['report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']:
        chk((E/'results'/T/r/f).is_file(), f'{r} results/{f}')

# 2. bundle integrity: every checksum valid
bundle = E/'results'/T/'lcat_results'
n = 0
for line in open(bundle/'CHECKSUMS.sha256'):
    h, name = line.split(maxsplit=1)
    name = name.strip()
    if hashlib.sha256((bundle/name).read_bytes()).hexdigest() == h:
        n += 1
    else:
        fail.append(f'checksum mismatch {name}')
chk(n >= 120, f'bundle checksums verified ({n})')

# 3. bundle content coverage
mj = json.load(open(bundle/'metrics.json'))
chk(len(mj['candidates']) == 5, f"metrics.json pools ({list(mj['candidates'].keys())})")
fasta_recs = sum(1 for l in open(bundle/'designed_sequences.fasta') if l.startswith('>'))
chk(fasta_recs == 72, f'fasta records {fasta_recs} (8+32+32)')
structs = len(list((bundle/'structures').glob('*.pdb')))
chk(structs == 98, f'bundle structures {structs} (33+1+32+32+1... actual)')

# 4. run_004 per-CDR data present
mc = json.load(open(E/'results'/T/'run_004_abflow_multi_cdr'/'raw'/'metrics_allcdrs.json'))
chk('RMSD(CA) CDRH3 aligned' in mc, 'run_004 per-CDR metrics')
print(f'FINAL END-TO-END: PASS {ok} / FAIL {len(fail)}')
if fail: print('\n'.join(sorted(set(fail))[:15]))
