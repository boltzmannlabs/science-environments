from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
o=terminal("cd %s && python3 code/analyze_candidates.py"%R)
print(o["output"][:6000],o.get("stderr","")[:2000])