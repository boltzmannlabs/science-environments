from sci_tools import terminal
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
PY='/home/boltzmann10/anaconda3/bin/python'
out=terminal(f'{PY} {TASK}/src/e12_developability.py {TASK}/egfr_results/e12_developability.json')
print(out['output'])
print('exit',out['exit_code'])
# check peptides module in conda base
