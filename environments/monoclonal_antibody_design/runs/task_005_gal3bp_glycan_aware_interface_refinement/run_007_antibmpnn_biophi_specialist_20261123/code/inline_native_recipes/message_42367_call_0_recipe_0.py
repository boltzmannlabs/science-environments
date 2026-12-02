import subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
t = (ROOT/"code/s05_interface_chem.py").read_text()
# also switch to v2 manifest (the replacement stage's output)
t = t.replace('man=json.load(open(os.path.join(ROOT,"raw","arms","build_manifest.json")))', 'man=json.load(open(os.path.join(ROOT,"raw","arms","build_manifest_v2.json")))')
(ROOT/"code/s05_interface_chem.py").write_text(t)
test = t.replace('for arm in man["arms"]:', 'for arm in ["CTRL-REF","CTRL-MUT1","G3BP-F1-02"]:')
test = test.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', f'ROOT = "{ROOT}"')
Path("/home/boltzmann10/.sci/cache/scratch/test_s05.py").write_text(test)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/test_s05.py"], capture_output=True, text=True, timeout=900)
print("EXIT", r.returncode); print(r.stdout[-500:]); print("ERR", r.stderr[-800:])