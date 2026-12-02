import subprocess, os

def run(cmd, t=180):
    e = dict(os.environ); e.pop("PYTHONPATH", None); e.pop("PYTHONHOME", None)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, env=e)
    print(f"$ {cmd}\n{r.stdout.strip()[:800]}\n{r.stderr.strip()[-300:]}\n")

# peptides descriptor sanity on known benchmark values (CDR1 parent GSIFNQYA should give PD1 -0.5175, PD2 -0.2162, charge -0.0072)
code = '''
import peptides
s = "GSIFNQYA"
pep = peptides.Peptide(s)
print("PD1_volume:", pep.descriptors().get("BLOSUM1"), "PD2_hydro:", pep.descriptors().get("BLOSUM2"), "charge(pH7.4):", pep.charge(pH=7.4))
'''
run(f'env -u PYTHONPATH -u PYTHONHOME /home/boltzmann10/anaconda3/envs/igdesign/bin/python -c "{code}"')
