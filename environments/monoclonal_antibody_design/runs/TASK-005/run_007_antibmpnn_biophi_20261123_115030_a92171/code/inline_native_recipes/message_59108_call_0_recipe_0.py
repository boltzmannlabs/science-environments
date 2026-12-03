from sci_tools import read_file
import json
p1="/home/boltzmann10/MONOCLONAL_SUBAGENT/opencode_hy4_recovery_20261125T064945Z/task5_subagent/resume_prompt.txt"
p2="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task5_subagent/controller.json"
p3="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/result_review/monitor_flag_reconciliation.md"
for p in (p2,p3):
    print("="*90); print(p)
    try:
        print(read_file(p, offset=1, limit=200)["content"][:14000])
    except Exception as e:
        print("ERR", e)
print("="*90,"\nORIGINAL REQUEST (first 3000):")
print(read_file(p1, offset=1, limit=40)["content"][:3000])