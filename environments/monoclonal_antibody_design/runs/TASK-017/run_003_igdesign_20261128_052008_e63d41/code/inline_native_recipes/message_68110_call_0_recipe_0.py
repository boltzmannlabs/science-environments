import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
spec=json.load(open(root+'/research/replacement_v2.json'))
spec['id']='BUNDLE_corrected_final'
write_file(root+'/research/replacement_corrected_final.json',json.dumps(spec,indent=2)+'\n')
print(spec['id'],[o['path'] for o in spec['outputs']])
