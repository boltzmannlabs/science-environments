import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(R+'/inputs/execution_records/plan.json'))
ep=next(e for e in plan['endpoints'] if e['id']=='aar')
arts=[f'{R}/raw/hcdr123_samples_r4.csv',f'{R}/raw/hcdr123_aar_r4.json']
ev={'outcome':'success','summary':'IgDesign HCDR123 masked reconstruction: 100 samples (10x10x1), seed 0; per-CDR AAR computed; 1-shot mean 0.761.',
 'artifacts':[{'path':p,'sha256':hashlib.sha256(open(p,'rb').read()).hexdigest()} for p in arts],
 'endpoints':[{'id':'aar','status':'computed','definition':ep['definition'],'control_id':ep['control_id'],'value':0.761,'evidence_path':'raw/hcdr123_aar_r4.json'}]}
open(R+'/inputs/execution_records/evidence_S1_123.json','w').write(json.dumps(ev,indent=2))
print('definition:',ep['definition']['metric'][:50],'control',ep['control_id'])
