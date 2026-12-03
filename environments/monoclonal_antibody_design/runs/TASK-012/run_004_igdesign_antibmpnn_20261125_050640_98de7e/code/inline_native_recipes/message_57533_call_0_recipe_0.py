import subprocess, json, os, hashlib
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
cc=subprocess.run(["python3",LED,"--root",ROOT,"check-complete"],capture_output=True,text=True).stdout.strip()
s=json.loads(subprocess.run(["python3",LED,"--root",ROOT,"status"],capture_output=True,text=True).stdout)
man=json.load(open(ROOT+"/acvr2b_results/RESULT_MANIFEST_review.json"))
bad=[k for k,v in man.items() if not os.path.exists(ROOT+"/"+k) or hashlib.sha256(open(ROOT+"/"+k,'rb').read()).hexdigest()!=v["sha256"]]
print("check-complete:",cc)
print("findings unresolved:",[f["id"] for f in s["findings"] if not f["decision"]])
print("active stage states:",{st["state"] for st in s["stages"] if st["superseded_by"] is None})
print("reviews:",[(r.get("verdict"),r.get("native_run_id")) for r in s["reviews"]])
print("manifest mismatches:",bad)
