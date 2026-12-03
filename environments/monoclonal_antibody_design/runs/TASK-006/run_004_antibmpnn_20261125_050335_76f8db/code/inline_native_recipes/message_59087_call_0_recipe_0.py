from sci_tools import read_file, terminal
import json
# Task7 reconciliation recipe
d=read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/result_review/monitor_flag_reconciliation.md")
print("===== Task7 recipe =====")
print(d["content"][:14000])

# controller config
d=read_file("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task6_subagent/controller.json")
print("\n===== task6 controller.json =====")
print(d["content"][:5000])
