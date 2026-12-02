import json
from sci_tools import terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
for s in plan['stages']:
    if s['id'] in ('S1_generate_hcdr3','S1_generate_hcdr123','S2_validity_shortlist','S3_predictor_structures','S4_scrmsd_package','S5_wfb_diagnostic'):
        reason='Planned local command referenced nonexistent run_stage_driver.py; corrected to task-owned code/stage_driver.py before any execution attempt.'
        r=terminal(f'python3 {LED} --root {RUN} block --stage {s["id"]} --reason "{reason}"')
        print('block',s['id'],r.get('exit_code'),str(r.get('output'))[:150])
