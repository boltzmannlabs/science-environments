import json
from sci_tools import write_file
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/research/replacement_BUNDLE.json'
d=json.load(open(p)); print('current id',d['id'],'deps',d['depends_on'],'outputs',[x['path'] for x in d['outputs']])
