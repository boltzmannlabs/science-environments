import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(R+'/inputs/execution_records/plan.json'))
eps={e['id']:e for e in plan['endpoints']}
outs=['tslp_results/candidates_r1.csv','tslp_results/designed_sequences_r1.fasta','tslp_results/shortlist_raw_r1.csv','inputs/selected_fv_sequences_r1.fasta']
arts=[{'path':f'{R}/{o}','sha256':hashlib.sha256(open(f'{R}/{o}','rb').read()).hexdigest()} for o in outs]
endpoints=[]
for eid,path,val in [('validity','tslp_results/candidates_r1.csv',200),('aar','tslp_results/shortlist_raw_r1.csv',0.761),('shortlist','tslp_results/shortlist_raw_r1.csv',10)]:
    endpoints.append({'id':eid,'status':'computed','definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'value':val,'evidence_path':path})
ev={'outcome':'success','summary':'V-01 validity: all 200 generated candidates mask-compliant; per-scope AAR tables carried; top-5 per scope by total independent CE after dedup plus native control (11 paired Fv records).','artifacts':arts,'endpoints':endpoints}
open(R+'/inputs/execution_records/evidence_S2.json','w').write(json.dumps(ev,indent=2))
