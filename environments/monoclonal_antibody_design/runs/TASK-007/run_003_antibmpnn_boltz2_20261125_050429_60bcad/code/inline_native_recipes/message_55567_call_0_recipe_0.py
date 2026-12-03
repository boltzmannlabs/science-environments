from sci_tools import terminal
TASK="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
r = terminal(f"find {TASK}/research -type f | sort && echo '=== EXECUTION ===' && find {TASK}/.execution -type f | sort | head -40 && echo '=== RUN001 ALL ===' && find {TASK}/run_001_huj3_cdr_fixed_framework_design -type f | sort")
print(r["output"][:12000])
