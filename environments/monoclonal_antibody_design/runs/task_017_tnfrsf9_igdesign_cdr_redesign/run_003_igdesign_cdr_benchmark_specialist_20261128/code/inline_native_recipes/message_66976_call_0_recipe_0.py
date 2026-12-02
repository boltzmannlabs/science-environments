import json
from sci_tools import write_file
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/replacement_EVAL_AAR.json'
d=json.load(open(p)); d['depends_on']=['GEN_HCDR3','GEN_HCDR123']
write_file(p,json.dumps(d,indent=2)+'\n'); print('deps fixed')
