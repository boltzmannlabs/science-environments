import subprocess
r = subprocess.run("grep -n 'chain_to_msa' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py | head", shell=True, capture_output=True, text=True)
print(r.stdout)
