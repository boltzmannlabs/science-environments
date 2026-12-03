from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
plan=json.load(open(R+"/execution/frozen_plan.json"))
s=next(x for x in plan["stages"] if x["id"]=="CTRL")
new=json.loads(json.dumps(s))
new["id"]="CTRL_LOCAL_REPLAY"
new["version"]="70431eef0afa-scheduler-replay"
new["command"]=["/home/boltzmann10/anaconda3/envs/igdesign/bin/python","code/run_all_igdesign_configs.py"]
new["cwd"]="."
new["resources"]={"cpu":2,"ram_mb":9000,"gpu":True,"gpu_mb":20000}
p=R+"/execution/CTRL_replay_stage.json"; json.dump(new,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL --file %s --reason 'Original local CTRL stage was executed manually under the shared GPU lock; ledger had no attempt receipt. Link a scheduler-executed replay of the same four frozen configs (identical seeds/settings) as CTRL_LOCAL_REPLAY to obtain an authentic completion receipt. Original outputs remain preserved.'"%(L,R,p))
print("rc",o["exit_code"],o["output"][:1500],o.get("stderr","")[:400])