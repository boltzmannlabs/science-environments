import subprocess, json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
L=['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','.']
# local stages ran manually (not via scheduler). The runtime's validate requires state 'validating'
# which only schedule/reconcile produce. Check ledger.py CLI for a manual completion path.
r=subprocess.run(L+['--help'],capture_output=True,text=True,cwd=TASK)
print(r.stdout)
r=subprocess.run(L+['reconcile'],capture_output=True,text=True,cwd=TASK)
print("reconcile:",r.stdout)