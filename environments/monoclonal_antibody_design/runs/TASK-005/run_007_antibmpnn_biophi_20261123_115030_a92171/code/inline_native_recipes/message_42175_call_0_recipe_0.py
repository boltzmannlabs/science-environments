from pathlib import Path
p = Path("/home/boltzmann10/.sci/cache/scratch/pilot_s03.py")
t = p.read_text()
t = t.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', 'ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"')
p.write_text(t)
import subprocess
r = subprocess.run(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/pilot_s03.py"], capture_output=True, text=True, timeout=900)
print("PILOT EXIT", r.returncode); print(r.stdout[-600:]); print("ERR", r.stderr[-500:])