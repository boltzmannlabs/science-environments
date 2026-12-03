from sci_tools import terminal,patch
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
p=N+"/src/code/armA_reselect.py";s=open(p).read()
s=s.replace('"selection_rule": "min sum per-CDR independent CE; deterministic row-ID tie-break; AAR evaluator only; max 12 per stratum"','"selection_rule": "min sum per-CDR independent CE; deterministic row-ID tie-break; AAR evaluator only; max 6 per stratum (12 total, leaving room for Arm B under 24-variant ceiling)"')
s=s.replace('if len(chosen) >= 12:','if len(chosen) >= 6:')
open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/armA_reselect.py"%N)["output"][:1000])
print(terminal("cd %s && python3 src/code/freeze_panel.py"%N)["output"][:1000])