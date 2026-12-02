import json, hashlib, os, subprocess
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
p=ROOT+"/result_review/reviewer_research_return.json"
print("exists",os.path.exists(p))
if os.path.exists(p):
    print("sha",sha(p),"expected 3d546f71d4069ea4df99e8c1da96a52fc01f45030e6b8cf86059c00a647cd0d9")
    d=json.load(open(p))
    print("keys",list(d.keys()))
    for k in ["schema_version","task_id","run_id","native_run_id","phase","worker","status","scientific_execution_performed","verdict","next_action"]:
        print(f"  {k}:",d.get(k))
    print("findings#",len(d.get("findings",[])),"artifacts",d.get("artifacts"))
    print("blockers",d.get("blockers"))
