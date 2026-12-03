import subprocess, os
e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)

# benchmark expects PD1=-0.5175 PD2=-0.2162 for GSIFNQYA. Check VHSE/Z-scales and other scales
code = '''
import peptides
d = peptides.Peptide("GSIFNQYA").descriptors()
for k in sorted(d):
    print(k, "=", round(d[k], 4))
'''
p = "/home/boltzmann10/.sci/cache/scratch/pd_all.py"
open(p, "w").write(code)
r = subprocess.run(f'env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/igdesign/bin/python {p}',
                   shell=True, capture_output=True, text=True, env=e, timeout=120)
print(r.stdout)
