import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
p=RUN/"execution/final_result_review.json"
print("exists:",p.exists(),"sha:",hashlib.sha256(p.read_bytes()).hexdigest())
d=json.loads(p.read_text())
print("top keys:",list(d.keys()))
for k in ["run_id","native_run_id","parent_native_run_id","phase","worker","status","scientific_execution_performed","verdict"]:
    if k in d: print(k,":",d[k])
fs=d.get("findings",[]); print("findings:",len(fs))
for f in fs: print(" ",f.get("finding_id"),"| owner:",f.get("owner"),"| severity:",f.get("severity"),"| stages:",f.get("affected_stages"))
# native receipt
rec=Path("/home/boltzmann10/.sci/subagent-runs/sa-0-d91a91f4.json")
print("native record exists:",rec.exists())
if rec.exists():
    r=json.loads(rec.read_text()); print("status:",r.get("status"),"specialist:",r.get("specialist"),"parent:",r.get("parent_run_id"),"started_at:",r.get("started_at"),"finished_at:",r.get("finished_at"))
