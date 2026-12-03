from sci_tools import terminal,read_file
import json,hashlib,os
P="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task14/verified-original-five-returns.json"
print("exists",os.path.exists(P), "size",os.path.getsize(P) if os.path.exists(P) else None)
print("sha256",hashlib.sha256(open(P,'rb').read()).hexdigest() if os.path.exists(P) else None)
d=json.load(open(P))
print("keys",list(d.keys()))
print(json.dumps(d,indent=1)[:3000])
print("\n=== task16 bounded dir ===")
T="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal("find %s -maxdepth 3 -type f -printf '%%p %%s\\n' | sort | head -80"%T)["output"])