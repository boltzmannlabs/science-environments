import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
import os
for f in sorted(os.listdir(R)):
    if f.endswith('.json') and 'receipt' not in f:
        d=json.load(open(R+'/'+f))
        print(f,'| phase',d.get('phase'),'| verdict',d.get('verdict'),'| unresolved',d.get('unresolved_required'),'| plan_sha',str(d.get('plan_sha256'))[:12],'| results_sha',str(d.get('results_sha256'))[:12],'| artifacts',len(d.get('artifacts',[])))
