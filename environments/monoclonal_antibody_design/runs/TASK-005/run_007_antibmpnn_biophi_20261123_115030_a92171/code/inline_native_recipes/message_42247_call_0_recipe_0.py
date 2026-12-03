from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s03_build_arms.py")
t = p.read_text()
old = '''        if want != cur:
            n_changed += 1
            keep = [l for l in lines if l[12:16].strip() in ("N", "CA", "C", "O", "CB")]
            out_lines.extend([l[:17] + want + l[20:] for l in keep])'''
new = '''        if want != cur:
            n_changed += 1
            keep_names = ("N", "CA", "C", "O") if want == "GLY" else ("N", "CA", "C", "O", "CB")
            keep = [l for l in lines if l[12:16].strip() in keep_names]
            out_lines.extend([l[:17] + want + l[20:] for l in keep])'''
assert old in t
t = t.replace(old, new)
p.write_text(t)
import ast; ast.parse(t); print("graft GLY fix applied; syntax OK")

# rebuild pilot with proper ARMS override (match actual indentation)
import subprocess
pilot = t.replace('''ARMS = {"CTRL-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"]),
        "CTRL-MUT1": (controls["CTRL-MUT1"]["VH"], controls["CTRL-MUT1"]["VL"])}''', '''ARMS = {}''')
assert 'ARMS = {}' in pilot
pilot = pilot.replace('OUT = os.path.join(ROOT, "raw", "arms")', 'OUT = "/home/boltzmann10/.sci/cache/scratch/pilot_arms"')
pilot = pilot.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', 'ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"')
# pilot: just CTRL-REF + G3BP-F1-02 (gly-containing) + CTRL-MUT1
pilot = pilot.replace('ARMS = {}', 'ARMS = {"PILOT-REF": (controls["CTRL-REF"]["VH"], controls["CTRL-REF"]["VL"]), "PILOT-MUT1": (controls["CTRL-MUT1"]["VH"], controls["CTRL-MUT1"]["VL"])}')
pilot = pilot.replace('for cid in SELECTED:', 'for cid in ["G3BP-F1-02"]:')
Path("/home/boltzmann10/.sci/cache/scratch/pilot_s03.py").write_text(pilot)
import shutil; shutil.rmtree("/home/boltzmann10/.sci/cache/scratch/pilot_arms", ignore_errors=True)
log = open("/home/boltzmann10/.sci/cache/scratch/pilot_s03.log", "w")
proc = subprocess.Popen(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/pilot_s03.py"], stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
print("pilot pid", proc.pid)