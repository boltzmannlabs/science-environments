from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/armA_reselect.py";s=open(p).read().replace('PARENT / "results/raw" / f"{scope}_best100_samples.csv"','PARENT / f"{scope}_best100_samples.csv"')
open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/armA_reselect.py"%N)["output"][:2000])