from sci_tools import terminal, write_file
import hashlib, json
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
p=root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_record.json"
rec=json.load(open(p))
print("phase",rec["phase"],"worker",rec["worker"],"native_run_id",rec["native_run_id"],"status",rec["status"])
print("artifacts:",len(rec["artifacts"]))
bad=[]
for a in rec["artifacts"]:
    path=a["path"]
    ok=path and __import__("os").path.isfile(path)
    h=hashlib.sha256(open(path,"rb").read()).hexdigest() if ok else None
    if h!=a["sha256"]: bad.append((path,a["sha256"][:12],h[:12] if h else None))
    print(("OK " if h==a["sha256"] else "BAD"),path.split("/")[-1],a["sha256"][:12])
print("MISMATCHES",bad)
