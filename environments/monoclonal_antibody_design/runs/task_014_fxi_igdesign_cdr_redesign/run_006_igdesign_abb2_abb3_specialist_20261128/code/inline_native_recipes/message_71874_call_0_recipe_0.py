from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
plan=json.load(open(R+"/execution/frozen_plan.json"))
s=next(x for x in plan["stages"] if x["id"]=="CTRL")
new=dict(s); new["kind"]="manual"; new["version"]="70431eef0afa-manual-executed"; new.pop("command",None); new.pop("cwd",None); new.pop("resources",None)
new["outputs"]=[{"path":"results/raw/hcdr3_1shot_samples.csv"},{"path":"results/raw/hcdr3_best100_samples.csv"},{"path":"results/raw/hcdr123_1shot_samples.csv"},{"path":"results/raw/hcdr123_best100_samples.csv"}]
p=R+"/execution/CTRL_manual_replacement.json"; json.dump(new,open(p,"w"),indent=1)
o=terminal("python3 %s --root %s replace-stage --stage CTRL --file %s --reason 'CTRL was genuinely executed by MAIN with four verified local IgDesign commands under the shared GPU lock; the frozen plan mislabelled it local. Replacement records the same operation/outputs/endpoints as manual so already-produced evidence can be validated without re-running the model.'"%(L,R,p))
print("rc",o["exit_code"],o["output"][:1500],o.get("stderr","")[:500])