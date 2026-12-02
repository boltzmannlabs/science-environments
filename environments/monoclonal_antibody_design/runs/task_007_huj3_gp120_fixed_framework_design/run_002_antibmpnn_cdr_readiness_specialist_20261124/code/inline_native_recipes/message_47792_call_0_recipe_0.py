import subprocess, os
e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
code = '''
import peptides
pep = peptides.Peptide("ARSKSTYISYNSNGYDY")
d = pep.descriptors()
print("CDR3 94-110: PD1 =", round(d["PD1"],4), "| PD2 =", round(d["PD2"],4), "| charge =", round(pep.charge(pH=7.4),4))
'''
p = "/home/boltzmann10/.sci/cache/scratch/pd3_check.py"
open(p, "w").write(code)
r = subprocess.run(f'env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/igdesign/bin/python {p}',
                   shell=True, capture_output=True, text=True, env=e, timeout=120)
print(r.stdout, r.stderr[-200:])
# expected: PD1 -0.2947, PD2 +0.2406, charge +0.9858
