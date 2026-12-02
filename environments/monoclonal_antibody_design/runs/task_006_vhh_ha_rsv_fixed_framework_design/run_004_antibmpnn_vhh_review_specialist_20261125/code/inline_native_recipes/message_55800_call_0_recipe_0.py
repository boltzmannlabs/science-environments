from sci_tools import read_file, terminal
import hashlib
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_record.json"
data=open(p,'rb').read()
print("sha256",hashlib.sha256(data).hexdigest())
print("expected 49cf827e5d9020ada65671423594c1542b41c70d17267005fdb9c31dd134f0eb")
d=read_file(p)
print(d["content"][:14000])
