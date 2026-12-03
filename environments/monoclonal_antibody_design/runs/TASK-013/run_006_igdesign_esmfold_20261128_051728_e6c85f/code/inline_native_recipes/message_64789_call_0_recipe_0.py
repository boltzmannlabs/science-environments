from sci_tools import terminal, write_file
import json, hashlib, os
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
SRC="/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/inputs"
# Create run tree
for d in ["research","configs","code","inputs/execution_records","inputs/execution_records/sampling_configs","logs","runs/pools","analysis","results/c5_results/raw","results/c5_results/structures","results/c5_results/figures","execution/evidence","execution/reviews","monitor"]:
    os.makedirs(os.path.join(RUN,d), exist_ok=True)
# Copy verified inputs
for f in ["5i5k_HLB.pdb","Eculizumab-C5.csv","masks.json","ag_crop.json"]:
    import shutil
    shutil.copy2(os.path.join(SRC,f), os.path.join(RUN,"inputs",f))
print(terminal("sha256sum "+RUN+"/inputs/*")["output"])
# export tool catalog
SESSION="20261128_051728_e6c85f"
r=terminal(f"python3 /home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py --home /home/boltzmann10 --session-id {SESSION} --output {RUN}/research/tool_catalog.json 2>&1 | sed -n '1,40p'")
print("CATALOG EXPORT:", r["output"])
