import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json'; d=json.load(open(p))
d.update({'antibmpnn_hcdr3_top1':'6b0a6f9bf6e78e99d59f7994','antibmpnn_hcdr3_top2':'6b0a6fa91505444128c1745f','antibmpnn_hcdr3_top3':'6b0a6fb61353028215fd9d53'})
open(p,'w').write(json.dumps(d,indent=2)); print('jobs recorded',len(d))
