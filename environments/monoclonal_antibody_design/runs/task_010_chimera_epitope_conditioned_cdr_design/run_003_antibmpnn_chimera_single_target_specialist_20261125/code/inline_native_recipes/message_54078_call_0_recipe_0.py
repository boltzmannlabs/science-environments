from sci_tools import terminal
r = terminal("""
grep -rn 'msa' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py | head -30
echo '=== compute_msa function ==='
sed -n '/def compute_msa/,/^def /p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/msa/mmseqs2.py | head -100
""", timeout=30)
print(r["output"][:5000])
