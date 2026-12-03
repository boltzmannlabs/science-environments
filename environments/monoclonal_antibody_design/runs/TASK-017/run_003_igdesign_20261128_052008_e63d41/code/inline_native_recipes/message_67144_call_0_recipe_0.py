import json
from sci_tools import read_file, write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/raw/af2_jobs.json'; j=json.loads(read_file(p)['content'])
j['hcdr3_only_rank3']='6b0a6becf6e78e99d59f7948'
j['hcdr123_rank1']='6b0a6bfb875caafbc1f0aadd'
write_file(p,json.dumps(j,indent=2)+'\n'); print(len(j))
