from sci_tools import terminal
import search_files if False else None
from sci_tools import search_files
r=search_files(pattern="*controller*",target="files",path="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/monitor")
print(r)
r2=terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/monitor/")
print(r2["output"])
