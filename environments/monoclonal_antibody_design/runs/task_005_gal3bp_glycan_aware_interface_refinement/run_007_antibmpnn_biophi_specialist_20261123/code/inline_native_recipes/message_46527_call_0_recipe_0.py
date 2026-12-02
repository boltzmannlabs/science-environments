from pathlib import Path
import ast, subprocess
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s09_md_analysis.py"; t = p.read_text()
t = t.replace('if_idx = np.array(sorted(set(list(if_fv)) + list(ag_if)))', 'if_idx = np.array(sorted(set(list(if_fv)) | set(list(ag_if))))')
p.write_text(t); ast.parse(t); print("fixed set union")
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s09_md_analysis.py"], capture_output=True, text=True, timeout=1200)
print("s09 EXIT", r.returncode); print(r.stdout[-900:]); print("ERR", r.stderr[-400:])