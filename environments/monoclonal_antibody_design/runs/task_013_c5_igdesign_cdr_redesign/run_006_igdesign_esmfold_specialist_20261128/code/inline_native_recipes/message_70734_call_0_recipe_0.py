import json, hashlib
from pathlib import Path
D=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13")
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
p=RUN/"research/antigen_researcher_reaffirmation_leaf.json"
print("exists:",p.exists())
h=hashlib.sha256(p.read_bytes()).hexdigest()
print("sha256:",h,"reported match:",h=="15b647a3412b5dcbdf020f48457cd1cef70b2ecc9ad5e527318ee0879a7b6450")
d=json.loads(p.read_text())
print("keys:",list(d.keys()))
print("native_run_id:",d.get("native_run_id"),"parent_native_run_id:",d.get("parent_native_run_id"),"parent_session_id:",d.get("parent_session_id"))
print("phase:",d.get("phase"),"status:",d.get("status"),"sci_exec:",d.get("scientific_execution_performed"),"worker:",d.get("worker"))
canon=json.loads(json.load(open(D/"actual-native-return.json"))["summary"])
cf={f['finding_id']:f for f in canon['findings']}; lf={f['finding_id']:f for f in d['findings']}
print("finding counts:",len(lf),"canonical:",len(cf))
allok=True
for fid in cf:
    diffs=[k for k in set(cf[fid])|set(lf.get(fid,{})) if cf[fid].get(k)!=lf.get(fid,{}).get(k)]
    if diffs: print("DIFF",fid,diffs); allok=False
print("ALL FINDING FIELDS EXACT MATCH:",allok)
# verify the native run record on disk
rec=Path(f"/home/boltzmann10/.sci/subagent-runs/sa-0-41d1507e.json")
print("native record exists:",rec.exists())
if rec.exists():
    r=json.loads(rec.read_text()); print("native status:",r.get("status"),"specialist:",r.get("specialist"),"parent:",r.get("parent_run_id"),"session:",r.get("parent_session_id"))
