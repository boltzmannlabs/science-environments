from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/armA_reselect.py";s=open(p).read().replace('PARENT = N / "src/inputs"','PARENT = N / "inputs"')
open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/armA_reselect.py"%N)["output"][:2000])
# fix control checks paths too: N=src, so phase root is parents[2]; inputs at N/inputs already correct, results at N/results
import json
print(terminal("ls %s/src/results/control_checks.json %s/results/"%(N,N))["output"][:600])