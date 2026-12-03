import json,hashlib
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=f'{RUN}/inputs/execution_records/replacement_S1_generate_hcdr123_r4.json'
d=json.load(open(p))
for a in d['inputs']:
    if a['path'].endswith('5J13.pdb'):
        a['path']='inputs/5J13_seqres.pdb'
        a['sha256']=hashlib.sha256(open(f'{RUN}/inputs/5J13_seqres.pdb','rb').read()).hexdigest()
open(p,'w').write(json.dumps(d,indent=2))
print('updated')
