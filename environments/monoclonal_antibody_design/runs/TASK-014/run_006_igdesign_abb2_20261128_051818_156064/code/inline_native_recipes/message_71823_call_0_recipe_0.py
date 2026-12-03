from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
o=terminal("cd %s && python3 code/compute_scrmsd_task14.py"%R)
print(o["output"][:7000],o.get("stderr","")[:2000])