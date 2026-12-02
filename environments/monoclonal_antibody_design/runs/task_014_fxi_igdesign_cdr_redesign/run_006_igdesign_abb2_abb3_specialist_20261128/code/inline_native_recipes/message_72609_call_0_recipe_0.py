from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
o=terminal("cd %s && python3 src/code/control_checks.py"%N)
print(o["output"][:3000],o.get("stderr","")[:1500])
print(terminal("ls -l %s/results/control_checks.json"%N)["output"])