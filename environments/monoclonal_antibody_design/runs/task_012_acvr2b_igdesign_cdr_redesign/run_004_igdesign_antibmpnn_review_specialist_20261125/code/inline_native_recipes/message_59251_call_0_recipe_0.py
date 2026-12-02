import subprocess, hashlib, os, json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
print("ledger check-complete:",subprocess.run(["python3",LED,"--root",ROOT,"check-complete"],capture_output=True,text=True).stdout.strip())
man=json.load(open(ROOT+"/acvr2b_results/RESULT_MANIFEST_review.json"))
print("manifest mismatches:",[k for k,v in man.items() if not os.path.exists(ROOT+"/"+k) or hashlib.sha256(open(ROOT+"/"+k,'rb').read()).hexdigest()!=v["sha256"]])
cfg=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task12_subagent/controller.json"))
print("controller enabled:",cfg["enabled"],"(read-only tick does not disable it)")
