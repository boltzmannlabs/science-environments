import json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
reqs=json.load(open(ROOT+'/src/inputs/submitted_requests/boltz2_payloads.json'))
for r in reqs:
    if r['member_id']=='reference': continue
    vh,vl=r['experiment_data']['Protein_Sequences']
    print(f"### {r['member_id']}")
    print('VH='+vh)
    print('VL='+vl)
