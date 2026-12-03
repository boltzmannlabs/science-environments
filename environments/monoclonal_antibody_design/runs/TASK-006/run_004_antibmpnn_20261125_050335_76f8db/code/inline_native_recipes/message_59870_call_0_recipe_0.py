from sci_tools import terminal
import json, hashlib
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
p=root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_fresh_record.json"
d=json.load(open(p))
bad=[]
for a in d["artifacts"]:
    path=a["path"]
    ok=os.path.isfile(path) if (os:=__import__("os")) else False
    h=hashlib.sha256(open(path,"rb").read()).hexdigest() if ok else None
    if h!=a["sha256"]: bad.append((path,a["sha256"][:10],h[:10] if h else None))
print("artifact checks:",len(d["artifacts"]),"mismatches:",len(bad))
for b in bad[:10]: print("BAD",b)
print("blockers:",d.get("blockers"))
print("verdict-ish top keys:",list(d.keys()))
