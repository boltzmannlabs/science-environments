from sci_tools import terminal
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/research -maxdepth 2 | sort; echo ---; find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/inputs/research -maxdepth 2 | sort")
print(r["output"][:9000])
