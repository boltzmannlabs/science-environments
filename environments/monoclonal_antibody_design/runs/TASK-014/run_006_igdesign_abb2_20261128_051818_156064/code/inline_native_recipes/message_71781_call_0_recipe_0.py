from sci_tools import read_file,terminal
T="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for f in ["code/run_abb3_lib.py","code/run_predictors.py","code/compute_scrmsd.py","raw/abb2_meta.json","code/canonicalize_outputs.py"]:
    p=T+"/"+f
    if os.path.exists(p):
        print("=====",f)
        print(read_file(p)["content"][:9000])
import os
print("=== abb3 meta files ===")
print(terminal("find %s -maxdepth 3 -name '*abb3*meta*' -printf '%%p %%s\\n' | head -20"%T)["output"])