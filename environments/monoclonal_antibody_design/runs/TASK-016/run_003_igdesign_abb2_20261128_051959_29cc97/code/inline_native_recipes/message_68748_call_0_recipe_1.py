import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
eps={e['id']:e for e in json.load(open(R+'/inputs/execution_records/plan.json'))['endpoints']}
outs=['raw/structures_meta_r3.json','raw/abb2_meta_r3.json','raw/abb3_meta_r3.json','raw/abb3lm_meta_r3.json','raw/esmfold_plddt_r3.json']
arts=[{'path':f'{R}/{o}','sha256':hashlib.sha256(open(f'{R}/{o}','rb').read()).hexdigest()} for o in outs]
ev={'outcome':'success','summary':'44 Fv structures (11 sequences x ABB2/ABB3/ABB3-LM/ESMFold) verified on disk; scRMSD computed for all with zero chain-match errors; native control re-evaluated under identical protocol.',
 'artifacts':arts,
 'endpoints':[{'id':'scrmsd','status':'computed','definition':eps['scrmsd']['definition'],'control_id':eps['scrmsd']['control_id'],'value':0.766,'evidence_path':'raw/scrmsd_all_r1.json'}]}
open(R+'/inputs/execution_records/evidence_S3_r3.json','w').write(json.dumps(ev,indent=2))
