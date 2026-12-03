import subprocess, json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
d=json.loads(subprocess.run(["python3",LED,"--root",ROOT,"status"],capture_output=True,text=True).stdout)
active=[s for s in d["stages"] if s["superseded_by"] is None]
from collections import Counter
print("active stages:",len(active),Counter(s["state"] for s in active))
print("active completed:",[s["id"] for s in active if s["state"]=="completed"])
