from sci_tools import terminal
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign -type f | sort")["output"][:8000])
print(terminal("find /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src -maxdepth 3 -type d -name 'task_014*' | sort")["output"])
print("=== igdesign env ===")
print(terminal("ls /home/boltzmann10/anaconda3/envs/igdesign/bin/python /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts 2>&1 | head -30")["output"])
print("=== igdesign source locations ===")
print(terminal("find /home/boltzmann10 -maxdepth 4 -type d -name 'igdesign' 2>/dev/null | head -20")["output"])