import subprocess
r = subprocess.run("grep -n 'WORKERS' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py | head -3", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("grep -n -A3 '^WORKERS' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py", shell=True, capture_output=True, text=True)
print(r2.stdout)
