import subprocess
r = subprocess.run("grep -rn 'not enabled in this conversation' /home/boltzmann10/Agent-Scientist --include='*.py' --include='*.ts' --include='*.js' -l", shell=True, capture_output=True, text=True)
print(r.stdout)
r2 = subprocess.run("grep -rn 'not enabled in this conversation' /home/boltzmann10/Agent-Scientist --include='*.py' | head -20", shell=True, capture_output=True, text=True)
print(r2.stdout)
