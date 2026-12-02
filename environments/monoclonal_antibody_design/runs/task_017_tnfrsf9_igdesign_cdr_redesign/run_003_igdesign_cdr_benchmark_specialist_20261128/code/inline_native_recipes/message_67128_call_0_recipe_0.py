import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/raw/af2_jobs.json'; j=json.load(open(p))
j['hcdr3_only_rank1']='6b0a6bca13ddcbfe62b45123'
j['hcdr3_only_rank2']='6b0a6bd81505444128c173f9'
write_file(p,json.dumps(j,indent=2)+'\n'); print(len(j),'jobs recorded')
