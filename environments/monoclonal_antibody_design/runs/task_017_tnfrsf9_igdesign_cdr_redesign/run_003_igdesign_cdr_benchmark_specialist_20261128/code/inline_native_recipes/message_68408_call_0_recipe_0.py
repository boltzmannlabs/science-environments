import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/research/replacement_BUNDLE.json'; d=json.load(open(p))
d['parameters']['documentation_correction']='report.md rank3 narrative mutation count 4 to 5 to match shortlist and FASTA; no measured value changed'
write_file(p,json.dumps(d,indent=2)+'\n'); print('updated')
