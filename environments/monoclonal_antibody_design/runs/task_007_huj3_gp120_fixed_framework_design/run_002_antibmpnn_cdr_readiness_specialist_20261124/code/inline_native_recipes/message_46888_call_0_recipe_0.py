import subprocess
r = subprocess.run("grep -rn 'def definition_dir' /home/boltzmann10/Agent-Scientist/sci_constants.py /home/boltzmann10/Agent-Scientist/agent/specialist_store.py /home/boltzmann10/Agent-Scientist/utils/*.py 2>/dev/null", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("grep -rn -A5 'def definition_dir' /home/boltzmann10/Agent-Scientist/sci_constants.py 2>/dev/null", shell=True, capture_output=True, text=True)
print(r2.stdout)
r3 = subprocess.run("find /home/boltzmann10/.sci -maxdepth 3 -name 'antibody-specialist-v2.json' 2>/dev/null", shell=True, capture_output=True, text=True)
print(r3.stdout)
