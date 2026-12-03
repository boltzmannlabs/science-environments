from sci_tools import terminal, search_files
# Inventory task output root
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign -maxdepth 2 | sort")
print(r["output"][:8000])
