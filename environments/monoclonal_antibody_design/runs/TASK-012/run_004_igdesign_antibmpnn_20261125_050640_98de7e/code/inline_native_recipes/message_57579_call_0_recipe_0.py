import subprocess, json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
print(subprocess.run(["python3",LED,"--root",ROOT,"check-complete"],capture_output=True,text=True).stdout.strip())
