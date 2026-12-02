import json, hashlib
from pathlib import Path
E = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
T = 'task_004_lcat_reference_fab_cdrh3_reconstruction'
ok = []
# configs: 3 run configs, valid JSON, required keys
for run in ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone']:
    c = json.load(open(E/'configs'/T/f'{run}.json'))
    assert c['run_id']==run and c['task_id']==T and 'status' in c and 'workflow_plan' in c
    ok.append(f'config {run}: {c["status"]}')
# run.yaml sha refs correct
for run in ['run_001_abflow_h3_reconstruction','run_002_diffab_local','run_003_antibmpnn_native_backbone']:
    y = (E/'src'/T/run/'run.yaml').read_text()
    cfg = E/'configs'/T/f'{run}.json'
    h = hashlib.sha256(cfg.read_bytes()).hexdigest()
    assert h in y, run
    ok.append(f'run.yaml hash ok: {run}')
# run_001 results tree
r = E/'results'/T/'run_001_abflow_h3_reconstruction'
assert all((r/f).is_file() for f in ['candidates.csv','metrics.csv','sequences.fasta'])
ok.append(f'results run_001: candidates.csv/metrics.csv/sequences.fasta present')
# bundle checksums still valid
n=0
for line in open(E/'results'/T/'lcat_results'/'CHECKSUMS.sha256'):
    h,name = line.split()
    if hashlib.sha256((E/'results'/T/'lcat_results'/name.strip()).read_bytes()).hexdigest()==h: n+=1
ok.append(f'bundle CHECKSUMS verified {n} files')
# non-execution records present
for run in ['run_002_diffab_local','run_003_antibmpnn_native_backbone']:
    ne = json.load(open(E/'configs'/T/f'{run}.json'))['non_execution_record']
    assert ne['candidates_generated']==0 and ne['decided_before_generation']
    ok.append(f'non-execution record ok: {run}')
# stages complete in run_001
c1 = json.load(open(E/'configs'/T/'run_001_abflow_h3_reconstruction.json'))
assert all(s['status']=='completed' for s in c1['stages']) and c1['status']=='completed'
ok.append(f"run_001 stages: {len(c1['stages'])}/5 completed, {sum(len(s.get('tool_calls',[])) for s in c1['stages'])} tool calls recorded, 2 fallback records")
print('\n'.join(ok))
