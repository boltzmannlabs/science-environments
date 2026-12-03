import json, subprocess, os, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
RESEARCH=ROOT+"/research"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

def ledger(*args):
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,*args],capture_output=True,text=True)
    ok = r.returncode==0
    print(("OK " if ok else "FAIL ")+" ".join(args[:2]),"|",(r.stdout or r.stderr)[:400].replace("\n"," "))
    return r, ok

# Validate benchmark record again
import shutil
env={k:v for k,v in os.environ.items() if k not in ("PYTHONPATH","PYTHONHOME","VIRTUAL_ENV")}
r=subprocess.run(["/home/boltzmann10/anaconda3/bin/python","/tmp/val_t9.py"],capture_output=True,text=True,env=env)
print("VALIDATION:\n",r.stdout)

# Import 5 research returns
returns=[
 ("leaf_returns/antigen-researcher-v2.json","sa-0-b4f5cccd"),
 ("leaf_returns/antibody-tool-scout-v2.json","sa-1-d69185f3"),
 ("leaf_returns/antibody-workflow-scientist-v2.json","sa-0-9b0a2c74"),
 ("leaf_returns/monoclonal-benchmark-analyst.json","sa-2-2f884c1c"),
 ("research_handoff_run005.json","sa-0-d39494f0"),  # coordinator won't import (worker not in WORKERS) -> skip
]
for rel,rn in returns:
    p=os.path.join(RESEARCH,rel)
    d=json.load(open(p))
    # ensure run_id/native_run_id point at actual receipts
    d["run_id"]="run_005"; d["native_run_id"]=rn
    fn="/tmp/ret_"+rn+".json"; json.dump(d,open(fn,"w"))
    ledger("import-return","--file",fn)
