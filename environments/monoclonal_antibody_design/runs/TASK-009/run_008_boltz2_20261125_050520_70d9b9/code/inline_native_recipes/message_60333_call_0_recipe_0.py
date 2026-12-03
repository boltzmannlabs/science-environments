import json, glob, os
# inspect saved wrapper files for record_path/sha256 and native_run_id
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/"
for fn in ["tool_shortlist_return.json","final_return.json","tool_discovery_handoff.json","leaf_returns/monoclonal-benchmark-analyst.json"]:
    d=json.load(open(base+fn))
    print(fn, "record_path=",d.get("record_path"),"sha256=",d.get("sha256"),"native_run_id=",d.get("native_run_id"))
# verify referenced hashes
import hashlib
for fn in ["tool_shortlist_return.json","final_return.json","tool_discovery_handoff.json","leaf_returns/monoclonal-benchmark-analyst.json"]:
    d=json.load(open(base+fn))
    rp=d.get("record_path"); sh=d.get("sha256")
    if rp and os.path.exists(rp):
        h=hashlib.sha256(open(rp,'rb').read()).hexdigest()
        print("CHECK",os.path.basename(fn),"->",os.path.basename(rp),"expected",sh[:12],"actual",h[:12],"MATCH" if h==sh else "MISMATCH")
