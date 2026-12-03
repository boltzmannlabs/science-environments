import subprocess
r=subprocess.run(['grep','-n','class E2EDataset','-A','60','/home/boltzmann10/lcat_task004/AbFlow/data/dataset.py'],capture_output=True,text=True)
print(r.stdout[:3500])
