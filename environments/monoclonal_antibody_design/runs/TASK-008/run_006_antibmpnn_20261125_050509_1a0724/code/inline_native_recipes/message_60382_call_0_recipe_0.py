from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
TASK='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_008_egfr_scfv_design.md'
out=terminal(f'{PY} {LEDGER} --root {ROOT} status')
print("=== status ===")
print(out['output'][:4000])
out=terminal(f'{PY} {LEDGER} --root {ROOT} init --help')
print("=== init --help ===")
print(out['output'][:3000])
out=terminal(f'{PY} {LEDGER} --root {ROOT} check-complete')
print("=== check-complete ===")
print(out['output'][:3000])
