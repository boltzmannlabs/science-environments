from sci_tools import terminal, search_files
import json, os

task_root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design"
out = terminal(f"find {task_root} -maxdepth 3 -type d | sort | head -100")
print(out["output"])
out2 = terminal(f"find {task_root} -maxdepth 2 -type f | sort | head -200")
print(out2["output"])
