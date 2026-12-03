from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Patch freeze hash placeholder
p=f"{NR}/plan_single_target_v1.json";d=json.load(open(p))
d["stages"][0]["inputs"][0]["sha256"]=sha(f"{NR}/work/prospective_freeze.json")
json.dump(d,open(p,'w'),indent=2)
r=terminal(f"{LED} import-plan --file {p} 2>&1",timeout=30);print(r["output"][:600])
r=terminal(f"{LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;print([x['id'] for x in json.load(sys.stdin)])\"",timeout=30);print("ready:",r["output"])
