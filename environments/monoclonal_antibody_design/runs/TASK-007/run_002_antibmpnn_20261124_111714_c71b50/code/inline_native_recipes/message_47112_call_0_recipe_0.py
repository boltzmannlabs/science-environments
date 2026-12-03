import subprocess
r = subprocess.run("wc -l /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/continue_seven.py", shell=True, capture_output=True, text=True)
print(r.stdout)
# how does it resume? search for session handling
r2 = subprocess.run("grep -n 'resume\\|known_session\\|session_id\\|create-if-missing\\|-c ' /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/continue_seven.py | head -40", shell=True, capture_output=True, text=True)
print(r2.stdout)
