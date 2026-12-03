import subprocess, os
e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)

code = '''
import peptides
# Check descriptor keys containing volume/hydro to find the exact benchmark ones
d = peptides.Peptide("GSIFNQYA").descriptors()
for k, v in sorted(d.items()):
    if any(t in k.lower() for t in ["blosum", "volume", "hydro", "z1", "z2", "fas", "levi"]):
        print(k, "=", v)
'''
p = "/home/boltzmann10/.sci/cache/scratch/pd_keys.py"
open(p, "w").write(code)
r = subprocess.run(f'env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/igdesign/bin/python {p}',
                   shell=True, capture_output=True, text=True, env=e, timeout=120)
print(r.stdout)
print(r.stderr[-300:])
