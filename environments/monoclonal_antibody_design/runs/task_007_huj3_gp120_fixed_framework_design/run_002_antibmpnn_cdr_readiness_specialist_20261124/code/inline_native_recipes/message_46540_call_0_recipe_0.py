import subprocess, json

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

r = subprocess.run(f'{ledger} --root "{task_dir}" status', shell=True, capture_output=True, text=True)
print("STATUS:", r.stdout[:2000], r.stderr[:500])

m = json.load(open(task_dir + "/monitor/latest.json"))
print("monitor checked_at:", m["checked_at"], "| ledger reasons:", m["completion"]["reasons"][:4])
