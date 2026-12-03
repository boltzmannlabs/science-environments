import subprocess, json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"check-complete"],capture_output=True,text=True)
print("check-complete:",r.stdout.strip())
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"status"],capture_output=True,text=True)
s=json.loads(r.stdout)
print("workers:",s["worker_coverage"])
print("stages:",[(x["id"],x["state"]) for x in s["stages"]])
