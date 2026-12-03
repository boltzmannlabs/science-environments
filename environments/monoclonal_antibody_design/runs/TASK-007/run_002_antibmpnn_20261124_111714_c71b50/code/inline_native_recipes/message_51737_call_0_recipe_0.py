import subprocess
r = subprocess.run("grep -n -B5 -A25 'approved worker, run ID and phase' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", shell=True, capture_output=True, text=True)
print(r.stdout)
