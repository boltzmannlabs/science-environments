import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/research/replacement_BUNDLE.json'; d=json.load(open(p))
d['id']='BUNDLE_corrected'
d['parameters']['note']='Post-review corrected canonical deliverables; shortlist structural attribution remapped by actual sequence identity; n_semantics clarified; byte-identical results/ copy.'
write_file(p,json.dumps(d,indent=2)+'\n'); print(d['id'])
