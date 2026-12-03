import subprocess, time
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# instrument: where does it hang? run pilot with progress prints via unbuffered + short timeout, capture phases
t = (ROOT/"code/s08_md.py").read_text()
pilot = t.replace('ARMS = json.load(open(os.path.join(ROOT, "inputs", "md_shortlist.json")))["selected_arms"]', 'ARMS = ["CTRL-REF"]')
pilot = pilot.replace('for seed in (1,2,3):', 'for seed in (1,):')
pilot = pilot.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', f'ROOT = "{ROOT}"')
pilot = pilot.replace('MD = os.path.join(ROOT, "raw", "tc04")', 'MD = "/home/boltzmann10/.sci/cache/scratch/md_pilot"')
pilot = pilot.replace('fixer, system, top = build(pdb)', 'print("build: start", flush=True)\n        fixer, system, top = build(pdb)\n        print("build: done", flush=True)')
pilot = pilot.replace('sim = app.Simulation(top, system, integ, Platform.getPlatformByName("OpenCL"), {"OpenCLPrecision": "single"})', 'print("sim: creating", flush=True)\n        sim = app.Simulation(top, system, integ, Platform.getPlatformByName("OpenCL"), {"OpenCLPrecision": "single"})\n        print("sim: created", flush=True)')
Path("/home/boltzmann10/.sci/cache/scratch/md_pilot_s08.py").write_text(pilot)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && timeout 240 env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python -u /home/boltzmann10/.sci/cache/scratch/md_pilot_s08.py"], capture_output=True, text=True)
print("EXIT", r.returncode); print(r.stdout[-500:]); print("ERR", r.stderr[-400:])