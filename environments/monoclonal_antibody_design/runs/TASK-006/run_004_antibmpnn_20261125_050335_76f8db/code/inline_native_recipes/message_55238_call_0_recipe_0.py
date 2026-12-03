from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY = "/home/boltzmann10/anaconda3/bin/python"
LDG = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
out = terminal(f'{PY} {LDG} --root {root} import-plan --file {root}/.execution/plan_full.json', timeout=120)
print("IMPORT:", out["output"][:2000])
