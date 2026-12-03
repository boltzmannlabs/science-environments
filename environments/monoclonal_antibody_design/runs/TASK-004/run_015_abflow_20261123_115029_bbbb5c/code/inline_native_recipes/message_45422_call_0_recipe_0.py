import subprocess
r=subprocess.run(['sed','-n','206,300p','/home/boltzmann10/lcat_task004/AbFlow/data/dataset.py'],capture_output=True,text=True)
print(r.stdout[:3200])
