import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/src/inputs/submitted_requests/boltz2_job_map.json'; d=json.load(open(p))
d.update({'igdesign_hcdr123_top1':'6b0a6f6a875caafbc1f0ab32','igdesign_hcdr123_top2':'6b0a6f79875caafbc1f0ab3d','igdesign_hcdr123_top3':'6b0a6f871353028215fd9d48'})
open(p,'w').write(json.dumps(d,indent=2)); print('jobs recorded',len(d))
