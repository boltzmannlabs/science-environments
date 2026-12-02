from sci_tools import read_file, terminal
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/input_recovery_20261125T070113Z/task6_subagent/resume_prompt.txt"
d=read_file(p)
print("=== resume_prompt.txt ===")
print(d["content"][:4000])
print()
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
out=terminal(f'{PY} {LDG} --root {root} check-complete',timeout=60)
print("=== check-complete ===")
print(out["output"][:1500])
