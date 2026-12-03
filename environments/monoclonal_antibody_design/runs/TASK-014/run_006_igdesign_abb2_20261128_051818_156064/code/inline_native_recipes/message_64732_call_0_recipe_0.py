from sci_tools import terminal, read_file
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print(terminal("python3 %s --help"%L)["output"])
print("=== ledger status ===")
print(terminal("python3 %s status --root %s"%(L,R))["output"][:10000])
print("=== existing task14 upstream runs ===")
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign -maxdepth 3 -type d | sort")["output"])
print(terminal("find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign -maxdepth 2 -type f -printf '%%p %%s\\n' | sort")["output"])