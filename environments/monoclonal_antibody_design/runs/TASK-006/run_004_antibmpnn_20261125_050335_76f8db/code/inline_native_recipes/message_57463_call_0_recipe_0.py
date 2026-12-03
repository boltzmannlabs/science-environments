from sci_tools import terminal
import json
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# Reconcile + full status snapshot fields
out=terminal(f'{PY} {LDG} --root {root} reconcile',timeout=120)
print("RECONCILE:",out["output"][:1200])
out=terminal(f'{PY} {LDG} --root {root} status',timeout=120)
st=json.loads(out["output"])
print("COMPLETE:",st["completion"]["complete"],"REASONS:",st["completion"]["reasons"])
print("STAGES:",[(s["id"],s["state"]) for s in st["stages"]])
print("REVIEWS:",[(r.get("native_run_id"),r.get("verdict")) for r in st["reviews"]])
print("JOBS(open):")
