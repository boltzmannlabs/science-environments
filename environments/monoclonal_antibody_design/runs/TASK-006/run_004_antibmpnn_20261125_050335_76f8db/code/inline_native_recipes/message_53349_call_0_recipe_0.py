from sci_tools import terminal, read_file
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY = "/home/boltzmann10/anaconda3/bin/python"
LDG = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Initialize ledger from original task file
out = terminal(f'{PY} {LDG} --root {root} init --task-file /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design.md', timeout=120)
print("INIT:", out["output"][:2000])
print()
# Status
out = terminal(f'{PY} {LDG} --root {root} status', timeout=60)
print("STATUS:", out["output"][:3000])
