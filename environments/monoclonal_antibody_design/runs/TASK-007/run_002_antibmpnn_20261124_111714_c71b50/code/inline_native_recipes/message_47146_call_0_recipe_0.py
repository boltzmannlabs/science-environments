import subprocess
r = subprocess.run("wc -l /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py; grep -n 'def \|session_id\|fresh\|new session\|restart\|rotate' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head -60", shell=True, capture_output=True, text=True)
print(r.stdout)
