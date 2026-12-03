from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/score_6hhc_phase.py";s=open(p).read().replace('RAW6 = N / "inputs/rcsb_6hhc_raw.pdb"','RAW6 = N / "src/inputs/rcsb_6hhc_raw.pdb"')
open(p,"w").write(s)
o=terminal("cd %s && python3 src/code/score_6hhc_phase.py"%N)
print(o["output"][:4000],o.get("stderr","")[:1500])