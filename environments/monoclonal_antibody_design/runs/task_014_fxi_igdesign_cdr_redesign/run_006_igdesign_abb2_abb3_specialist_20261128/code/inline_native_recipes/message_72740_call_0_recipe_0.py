from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
o=terminal("cd %s && python3 src/code/build_phase_bundle.py"%N)
print(o["output"][:2500],o.get("stderr","")[:1200])