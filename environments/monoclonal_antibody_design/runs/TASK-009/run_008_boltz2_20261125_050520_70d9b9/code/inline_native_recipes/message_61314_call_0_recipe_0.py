import json, subprocess, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# 1) bundle integrity against review manifest
m=json.load(open(ROOT+"/review_manifest_run005.json"))
print("=== bundle hash verification ===")
allok=True
for f in m["files"]:
    p=ROOT+"/"+f["path"]
    ok=os.path.exists(p) and sha(p)==f["sha256"]
    allok &= ok
    print(("OK " if ok else "FAIL ")+f["path"])
print("ALL BUNDLE HASHES OK:",allok)
# 2) ledger status
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"status"],capture_output=True,text=True)
s=json.loads(r.stdout)
print("\n=== ledger ===")
print(" completed:",s["completion"]["complete"],"reasons:",s["completion"]["reasons"])
print(" workers:",s["worker_coverage"])
print(" stages:",[(x["id"],x["state"]) for x in s["stages"]])
print(" returns:",len(s["returns"]),"findings:",len(s["findings"]),"undecided:",sum(1 for f in s["findings"] if not f.get("decision")))
print(" reviews:",[(x.get("worker"),x.get("phase"),x.get("run_id")) for x in s["reviews"]])
# 3) native closure
cmd=["python3","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py",
     "--config","/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task9_subagent/controller.json","--read-only"]
d=json.loads(subprocess.run(cmd,capture_output=True,text=True,timeout=120).stdout)
print("\n=== native controller ===")
print(" closure:",d["completion"])
print(" missing_return_roles:",d["routing"]["missing_return_roles"],"active:",d["routing"]["active"])
