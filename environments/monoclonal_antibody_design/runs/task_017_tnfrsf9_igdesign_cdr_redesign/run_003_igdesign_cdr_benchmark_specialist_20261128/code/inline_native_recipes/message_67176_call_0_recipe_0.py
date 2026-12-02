import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/raw/af2_jobs.json'; j=json.load(open(p))
j['hcdr123_rank2']='6b0a6c19875caafbc1f0aaeb'
j['hcdr123_rank3']='6b0a6c2813ddcbfe62b4513a'
write_file(p,json.dumps(j,indent=2)+'\n'); print('all jobs',json.dumps(j,indent=2))
