import subprocess
r = subprocess.run("sed -n '140,200p' /home/boltzmann10/Agent-Scientist/agent/specialist_store.py", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("ls /home/boltzmann10/.sci/specialists/ 2>/dev/null; ls /home/boltzmann10/.sci/specialists/antibody-specialist-v2* 2>/dev/null", shell=True, capture_output=True, text=True)
print(r2.stdout, r2.stderr)
