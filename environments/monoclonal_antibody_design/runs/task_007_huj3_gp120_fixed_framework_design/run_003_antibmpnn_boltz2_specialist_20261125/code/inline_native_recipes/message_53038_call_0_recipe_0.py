from sci_tools import terminal
import json

# Check current state of task root
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design -maxdepth 3 -type d | head -50; echo '---'; find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design -maxdepth 2 -type f | head -50")
print(r["output"][:8000])
