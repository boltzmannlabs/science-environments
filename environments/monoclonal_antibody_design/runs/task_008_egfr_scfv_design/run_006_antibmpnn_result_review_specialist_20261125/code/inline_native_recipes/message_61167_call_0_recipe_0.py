from sci_tools import terminal
import json
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
o=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
print('FINAL ledger check-complete:',o['output'])
# rerun closure probe after README (README not a validated artifact)
o2=terminal('/home/boltzmann10/anaconda3/bin/python /tmp/closure_probe.py')
j=json.loads(o2['output'])
print('FINAL controller closure:',j['closure'])
print('missing_return_roles:',j['missing_return_roles'],'| active:',j['active'],'| ledger_complete:',j['ledger_complete'])
