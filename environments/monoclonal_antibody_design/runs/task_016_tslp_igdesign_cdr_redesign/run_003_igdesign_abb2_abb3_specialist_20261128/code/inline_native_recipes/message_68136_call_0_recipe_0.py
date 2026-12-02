import json,hashlib
from sci_tools import write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
ep=next(e for e in plan['endpoints'] if e['id']=='aar')
arts=[f'{RUN}/raw/hcdr123_samples_r4.csv',f'{RUN}/raw/hcdr123_aar_r4.json']
ev={'outcome':'success','summary':'IgDesign HCDR123 masked reconstruction: 100 samples (10x10x1), seed 0; per-CDR AAR computed; 1-shot mean 0.761.',
 'artifacts':[{'path':p,'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest()} for p in arts],
 'endpoints':[{'id':'aar','status':'computed','definition':ep['definition'],'control_id':ep['control_id'],'value':0.761,'evidence_path':'raw/hcdr123_aar_r4.json'}]}
write_file(f'{RUN}/inputs/execution_records/evidence_S1_123.json',json.dumps(ev,indent=2))
print('updated')
