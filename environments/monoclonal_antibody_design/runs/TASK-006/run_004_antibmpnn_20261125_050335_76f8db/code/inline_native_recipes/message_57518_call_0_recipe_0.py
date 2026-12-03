from sci_tools import terminal
import json
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
c=json.loads(terminal(f'{PY} {LDG} --root {root} check-complete',timeout=60)["output"])
r=json.loads(terminal(f'{PY} {LDG} --root {root} reconcile',timeout=60)["output"])
print("complete:",c["complete"],"reasons:",c["reasons"])
print("results_sha256:",c["results_sha256"])
print("reconcile_changes:",r["changes"])
