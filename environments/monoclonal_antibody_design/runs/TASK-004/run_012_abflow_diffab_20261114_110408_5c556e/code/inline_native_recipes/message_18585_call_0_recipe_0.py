import json, hashlib
from pathlib import Path
E = Path('.')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
fixes = {
 'run_002_diffab_local': {'d1': None, 'd1b': {'prior_call':'d1','error':'first graft wrote insertion codes into wrong PDB columns -> Bio.PDB parse failure','recovery':'column-correct regraft of all 32','protocol_difference':'none — numbering layout only'}, 'd3': {'prior_call':'d3-attempt-1','error':'DockQ silently 0: evaluator shells ./DockQ/DockQ.py relative to repo; driver had not chdir-ed','recovery':'chdir to repo; native-vs-native control (AAR 1.0/TM 1.0) then full rescore of all 64 candidates','protocol_difference':'none — execution environment only'}},
 'run_003_antibmpnn_native_backbone': {'a3': {'prior_call':'a3-attempt-1','error':'same DockQ cwd artifact as run_002','recovery':'same chdir fix + rescore','protocol_difference':'none'}},
}
for run, tc_fixes in fixes.items():
    p = E/'configs'/T/f'{run}.json'
    c = json.load(open(p))
    for st in c['stages']:
        for tc in st.get('tool_calls',[]):
            if tc['call_id'] in tc_fixes:
                v = tc_fixes[tc['call_id']]
                tc['fallback'] = v if v else None
    p.write_text(json.dumps(c, indent=2)+'\n')
    y = E/'src'/T/run/'run.yaml'
    yt = y.read_text()
    old = yt.split('sha256: ')[1].split('\n')[0]
    y.write_text(yt.replace(old, hashlib.sha256(p.read_bytes()).hexdigest()))
print('fallback keys normalized')
# re-verify
ok, fail = 0, []
for r in ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone','run_004_abflow_multi_cdr']:
    c = json.load(open(E/'configs'/T/f'{r}.json'))
    for st in c['stages']:
        for tc in st.get('tool_calls',[]):
            if 'fallback' in tc: ok += 1
            else: fail.append(f'{r}/{tc["call_id"]}')
    y = (E/'src'/T/r/'run.yaml').read_text()
    h = hashlib.sha256((E/'configs'/T/f'{r}.json').read_bytes()).hexdigest()
    if h not in y: fail.append(f'{r} yaml')
print('PASS', ok, '/ FAIL', len(fail), fail if fail else '')
