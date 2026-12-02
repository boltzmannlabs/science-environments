from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
o=terminal(f'{PY} {LEDGER} --root {ROOT} import-plan --file {ROOT}/.execution/plan.json')
print(o['output'])
o2=terminal(f'{PY} {LEDGER} --root {ROOT} ready')
print('ready:',o2['output'][:400])
