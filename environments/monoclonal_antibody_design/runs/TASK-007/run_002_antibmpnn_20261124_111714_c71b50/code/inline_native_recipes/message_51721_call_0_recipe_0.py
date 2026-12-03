import subprocess

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ret = f"{task_dir}/research/returns/research_return.json"

r = subprocess.run(f'{ledger} --root "{task_dir}" import-return --file "{ret}"', shell=True, capture_output=True, text=True)
print("RC", r.returncode)
print(r.stdout[:2000])
print(r.stderr[-800:])
