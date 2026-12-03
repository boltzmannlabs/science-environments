import json
from sci_tools import terminal, write_file
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=f'{RUN}/inputs/execution_records/plan.json'
d=json.load(open(p))
for s in d['stages']:
    if s['id'] in ('S4_scrmsd_package','S5_wfb_diagnostic') and 'S2_validity_shortlist' not in s['depends_on']:
        s['depends_on'].append('S2_validity_shortlist')
write_file(p,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} import-plan --file {p}')
print(r['exit_code'],r['output'][:2500])
