from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
for cmd in ['import-plan','import-return','validate','record-review','amend-endpoint','block','decide','invalidate','schedule','reconcile','replace-stage','ready']:
    o=terminal(f'{PY} {LEDGER} --root {ROOT} {cmd} --help')
    print(f"=== {cmd} ===")
    print(o['output'][:1500])
