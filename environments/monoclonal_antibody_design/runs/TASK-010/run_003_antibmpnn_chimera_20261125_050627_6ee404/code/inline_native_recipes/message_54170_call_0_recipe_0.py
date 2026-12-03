from sci_tools import terminal
r = terminal("""
grep -rn 'def compute_msa' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/ 2>/dev/null
echo '=== main.py compute_msa call context ==='
sed -n '595,625p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/main.py
echo '=== mmseqs2 compute_msa ==='
sed -n '1,160p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/msa/mmseqs2.py
""", timeout=30)
print(r["output"][:6000])
