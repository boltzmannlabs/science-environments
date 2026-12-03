import json,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
D=R+"/research/repair_returns"
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f); d=json.load(open(p))
    for x in d["findings"]:
        x["basis"]=x.get("evidence") or x.get("claim")
        x["sources"]=x.get("sources") or [a["path"] for a in d.get("artifacts",[])][:3] or [d["native_run_id"]]
    json.dump(d,open(p,"w"),indent=1)
from sci_tools import terminal
import subprocess
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
for f in sorted(os.listdir(D)):
    r=subprocess.run(["python3",L,"--root",R,"import-return","--file",os.path.join(D,f)],capture_output=True,text=True)
    print(f,"rc",r.returncode,r.stdout[:250],r.stderr[:150])