import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json'; d=json.load(open(p))
d.update({'igdesign_hcdr3_top1':'6b0a6f3b1505444128c17447','igdesign_hcdr3_top2':'6b0a6f481505444128c17452','igdesign_hcdr3_top3':'6b0a6f551353028215fd9d3d'})
open(p,'w').write(json.dumps(d,indent=2)); print('jobs recorded',len(d))
