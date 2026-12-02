import subprocess

# Record MAIN decisions on the research findings, then build the stage plan.
task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

r = subprocess.run(f'{ledger} --root "{task_dir}" decide --help', shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run(f'{ledger} --root "{task_dir}" import-plan --help', shell=True, capture_output=True, text=True)
print(r2.stdout)
