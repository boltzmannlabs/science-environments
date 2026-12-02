from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
print(terminal("grep -n '^N =' %s/src/code/control_checks.py"%N)["output"])
import os
os.makedirs(N+"/src/results",exist_ok=True)
print("created src/results; keeping existing output path (src/results) consistent with module N")
print(terminal("cd %s && python3 src/code/control_checks.py"%N)["output"][:2500])