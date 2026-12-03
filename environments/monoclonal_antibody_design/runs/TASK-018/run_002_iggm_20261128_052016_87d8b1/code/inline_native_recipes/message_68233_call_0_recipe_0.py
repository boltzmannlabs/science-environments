import json, pathlib, hashlib
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
cfg=json.loads((RES/'run.json').read_text())
for name,rec in cfg['artifacts'].items():
 p=RES/name
 ok=p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==rec['sha256']
 print(name,'OK' if ok else 'DRIFT')
# update stored hashes for changed files
for name in ['run.json','report.md']:
 cfg['artifacts'][name]={'path':f'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/{name}',
   'sha256':hashlib.sha256((RES/name).read_bytes()).hexdigest()}
# self-hash issue: write then set own hash last (best effort; report the final hash separately)
(RES/'run.json').write_text(json.dumps(cfg,indent=2)+'\n')
print('final run.json sha',hashlib.sha256((RES/'run.json').read_bytes()).hexdigest())
