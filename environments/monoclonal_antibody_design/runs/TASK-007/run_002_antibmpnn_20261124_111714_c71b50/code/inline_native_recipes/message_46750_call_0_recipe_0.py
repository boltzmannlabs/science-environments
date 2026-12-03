import subprocess, glob, os, json

# locate session DB and check saved_specialists for this session
r = subprocess.run("ls /home/boltzmann10/.sci/cache/ | head; find /home/boltzmann10/.sci -maxdepth 2 -name '*.db' -o -maxdepth 2 -name 'sessions*' 2>/dev/null | head", shell=True, capture_output=True, text=True)
print(r.stdout, r.stderr)

# find session storage in code
r2 = subprocess.run("grep -rn 'def get_session_model_config_value\\|sessions.db\\|session_db' /home/boltzmann10/Agent-Scientist/sci_cli/*.py /home/boltzmann10/Agent-Scientist/agent/*.py 2>/dev/null | grep -i 'db\\|sqlite\\|path' | head -15", shell=True, capture_output=True, text=True)
print(r2.stdout)
