from sci_tools import terminal
import json, hashlib, os
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
p=root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_fresh_record.json"
print("exists:",os.path.isfile(p))
if os.path.isfile(p):
    data=open(p,"rb").read()
    print("sha256:",hashlib.sha256(data).hexdigest())
    print("expected: 999b746499223c3b0808a564569f9512af2c6e6be035e9d9fd4ba1316a781d18")
    d=json.loads(data)
    print("phase",d.get("phase"),"worker",d.get("worker"),"native_run_id",d.get("native_run_id"),"status",d.get("status"))
    print("findings:",len(d.get("findings",[])),"artifacts:",len(d.get("artifacts",[])))
    print("finding ids:",[f.get("finding_id") for f in d.get("findings",[])])
