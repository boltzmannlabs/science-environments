from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
p=R+"/execution/CTRL_replay_stage.json"; d=json.load(open(p))
for o in d["outputs"]:
    o["path"]=o["path"].replace("_samples.csv","_replay_samples.csv")
json.dump(d,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL --file %s --reason 'Scheduler replay of identical frozen four-config control generation under the shared GPU lock; distinct versioned outputs preserve originals; downstream slots remap automatically.'"%(L,R,p))
print("rc",o["exit_code"],o["output"][:1500],o.get("stderr","")[:400])