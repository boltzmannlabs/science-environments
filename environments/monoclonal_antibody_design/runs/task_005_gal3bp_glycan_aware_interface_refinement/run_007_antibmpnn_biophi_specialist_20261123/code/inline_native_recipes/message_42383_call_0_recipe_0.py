from pathlib import Path
import subprocess, ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s05_interface_chem.py"
t = p.read_text()
old = '''                    best = None
                    for hxyz in hs:
                        v1 = hxyz - d["xyz"]; v2 = ac["xyz"] - hxyz
                        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
                        if n1 < 1e-6 or n2 < 1e-6: continue
                        cosang = np.dot(v1, v2)/(n1*n2)
                        ang = math.degrees(math.acos(max(-1, min(1, cosang))))
                        dha = np.linalg.norm(hxyz - ac["xyz"])
                        if best is None or ang > best[0]:
                            best = (ang, dha)'''
new = '''                    best = None
                    for hxyz in hs:
                        # D-H...A angle at the H vertex: vectors H->D and H->A; linear bond ~180 deg
                        v1 = d["xyz"] - hxyz; v2 = ac["xyz"] - hxyz
                        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
                        if n1 < 1e-6 or n2 < 1e-6: continue
                        cosang = np.dot(v1, v2)/(n1*n2)
                        ang = math.degrees(math.acos(max(-1, min(1, cosang))))
                        dha = np.linalg.norm(hxyz - ac["xyz"])
                        if best is None or ang > best[0]:
                            best = (ang, dha)'''
assert old in t
t = t.replace(old, new)
p.write_text(t); ast.parse(t); print("angle convention fixed (D-H...A at H vertex)")
test = t.replace('for arm in man["arms"]:', 'for arm in ["CTRL-REF","CTRL-MUT1","G3BP-F1-02"]:')
test = test.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))', f'ROOT = "{ROOT}"')
Path("/home/boltzmann10/.sci/cache/scratch/test_s05.py").write_text(test)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/test_s05.py"], capture_output=True, text=True, timeout=900)
print("EXIT", r.returncode); print(r.stdout[-400:]); print("ERR", r.stderr[-500:])