import subprocess

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
taskdef = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design.md"

r = subprocess.run(
    f'{ledger} --root "{task_dir}" init --task-id task_007_huj3_gp120_fixed_framework_design --task-file "{taskdef}" '
    f'--required-output antibody_design_bundle',
    shell=True, capture_output=True, text=True)
print("RC", r.returncode)
print(r.stdout)
print(r.stderr)
