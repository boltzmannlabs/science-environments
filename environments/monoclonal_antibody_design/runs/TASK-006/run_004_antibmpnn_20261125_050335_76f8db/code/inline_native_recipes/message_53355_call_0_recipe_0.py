from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY = "/home/boltzmann10/anaconda3/bin/python"
LDG = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
out = terminal(f'{PY} {LDG} --root {root} init --task-id task_006_vhh_ha_rsv_fixed_framework_design --task-file /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design.md --required-output "antibody_design_bundle under /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/<run_id>/"', timeout=120)
print(out["output"][:1500])
