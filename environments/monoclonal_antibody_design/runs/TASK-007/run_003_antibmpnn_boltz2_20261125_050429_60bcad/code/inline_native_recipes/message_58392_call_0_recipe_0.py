from sci_tools import terminal
r=terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/monitor/ && echo '=== controller script search ===' && find /home/boltzmann10/MONOCLONAL_SUBAGENT -maxdepth 3 -iname '*controller*' -o -iname '*monitor*' 2>/dev/null | head -20")
print(r["output"])
