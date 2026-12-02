from sci_tools import read_file,terminal
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
print(read_file(N+"/research/operator_native_lineage.json")["content"][:12000])
print("\n=== research files ===")
print(terminal("find %s/research -maxdepth 1 -type f -printf '%%f %%s\\n' | sort"%N)["output"])