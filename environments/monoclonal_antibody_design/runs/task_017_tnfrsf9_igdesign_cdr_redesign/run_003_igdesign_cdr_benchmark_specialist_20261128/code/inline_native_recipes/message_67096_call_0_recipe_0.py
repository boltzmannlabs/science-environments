import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/raw/af2_jobs.json'
jobs={'reference_utomilumab':'6b0a6bb513ddcbfe62b45117'}
write_file(p,json.dumps(jobs,indent=2)+'\n'); print('recorded',jobs)
