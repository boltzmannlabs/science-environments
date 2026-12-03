import subprocess, json, hashlib, os
from pathlib import Path
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
CFG='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent/controller.json'
print("FINAL ledger:",subprocess.run(["python3",LED,"--root",ROOT,"check-complete"],capture_output=True,text=True).stdout.strip())
r=subprocess.run(['python3',ROOT+'/monitor/tick_readonly.py'],capture_output=True,text=True)
print("FINAL controller tick (read-only):",r.stdout.strip().replace('\n',' '))
cfg=json.loads(Path(CFG).read_text())
print("controller enabled:",cfg['enabled'])
man=json.load(open(ROOT+"/acvr2b_results/RESULT_MANIFEST_review.json"))
print("manifest mismatches:",[k for k,v in man.items() if hashlib.sha256(open(ROOT+"/"+k,'rb').read()).hexdigest()!=v["sha256"]])
print("COMPLETE_STATUS status:",json.load(open(ROOT+'/monitor/COMPLETE_STATUS.json'))['status'])
