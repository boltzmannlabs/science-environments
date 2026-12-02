import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
sel=json.load(open(root+'/raw/fold_set.json'))
for s in sel:
    payload={'job_name':'Multimer_Structure_Prediction','experiment_data':{'input_path':f"{s['vh']}:{s['vl']}"}}
    p=root+f"/raw/fold_payload_{s['id']}.json"; write_file(p,json.dumps(payload))
    print(s['id'], len(payload['experiment_data']['input_path']))
