import subprocess, json, hashlib, os
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
p=subprocess.run(["python3",LED,"--root",ROOT,"check-complete"],capture_output=True,text=True)
print("FINAL check-complete:",p.stdout.strip())
s=subprocess.run(["python3",LED,"--root",ROOT,"status"],capture_output=True,text=True)
d=json.loads(s.stdout)
from collections import Counter
print("finding decisions:",Counter(f["decision"] for f in d["findings"]))
print("stage states:",Counter(st["state"] for st in d["stages"]))
print("reviews recorded:",len(d["reviews"]),d["reviews"][0]["verdict"] if d["reviews"] else None)
print("worker coverage:",d["worker_coverage"])
# Verify manifest files all still present and matching
man=json.load(open(ROOT+"/acvr2b_results/RESULT_MANIFEST_review.json"))
bad=[k for k,v in man.items() if not os.path.exists(ROOT+"/"+k) or hashlib.sha256(open(ROOT+"/"+k,'rb').read()).hexdigest()!=v["sha256"]]
print("manifest files mismatched/missing:",bad)
