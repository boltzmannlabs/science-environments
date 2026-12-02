from sci_tools import terminal, read_file
import json, hashlib
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
run=root+"/run_001_ppiflow_antibmpnn_boltz2"
man=json.load(open(run+"/evaluation/review_manifest_v2.json"))
bad=[]
for rel,h in man["bundle_files"].items():
    cur=hashlib.sha256(open(root+"/"+rel,"rb").read()).hexdigest()
    if cur!=h: bad.append(rel)
print("bundle files checked:",len(man["bundle_files"]),"changed:",bad)
# read state file before overwrite
d=read_file(root+"/STATE.md")
print("STATE lines:",d["total_lines"])
