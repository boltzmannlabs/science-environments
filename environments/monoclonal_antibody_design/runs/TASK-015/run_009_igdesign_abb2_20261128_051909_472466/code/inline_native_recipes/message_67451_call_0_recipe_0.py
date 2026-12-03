import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
reqs=json.load(open(ROOT+'/src/inputs/submitted_requests/boltz2_payloads.json'))
state={'reference':{'doc_id':'6b0a6f201353028215fd9d32','experiment_name':'Boltz-2 - 20261128-060518Z - b784d6'}}
p=ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json'
open(p,'w').write(json.dumps(state,indent=2))
# print each candidate's exact payload to copy mechanically from the file
for r in reqs:
    if r['member_id']=='reference': continue
    print(r['member_id'],'|',json.dumps(r['experiment_data']['Protein_Sequences'])[:80])
