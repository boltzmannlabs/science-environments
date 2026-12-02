import subprocess, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
t = (ROOT/"code/s08_md.py").read_text()
pilot = t.replace('ARMS = json.load(open(os.path.join(ROOT, "inputs", "md_shortlist.json")))["selected_arms"]', 'ARMS = ["CTRL-REF"]')
pilot = pilot.replace('for seed in (1,2,3):', 'for seed in (1,):')
pilot = pilot.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', f'ROOT = "{ROOT}"')
pilot = pilot.replace('MD = os.path.join(ROOT, "raw", "tc04")', 'MD = "/home/boltzmann10/.sci/cache/scratch/md_pilot"')
Path("/home/boltzmann10/.sci/cache/scratch/md_pilot_s08.py").write_text(pilot)
t0=time.time()
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && timeout 280 env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/md_pilot_s08.py"], capture_output=True, text=True)
print("smoke EXIT", r.returncode, f"{time.time()-t0:.0f}s"); print(r.stdout[-400:]); print("ERR", r.stderr[-300:])