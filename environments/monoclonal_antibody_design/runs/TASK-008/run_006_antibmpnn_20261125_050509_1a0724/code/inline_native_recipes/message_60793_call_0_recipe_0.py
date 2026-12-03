from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
PY='/home/boltzmann10/anaconda3/bin/python'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
o=terminal(f'{PY} {LEDGER} --root {ROOT} validate --stage extract_and_e12 --evidence {ROOT}/.execution/evidence_extract.json')
print('validate extract:',o['output'][:600])
o2=terminal(f'{PY} {LEDGER} --root {ROOT} ready')
print('ready:',[r['id'] for r in json.loads(o2['output'])] if o2['output'].startswith('[') else o2['output'][:300])
