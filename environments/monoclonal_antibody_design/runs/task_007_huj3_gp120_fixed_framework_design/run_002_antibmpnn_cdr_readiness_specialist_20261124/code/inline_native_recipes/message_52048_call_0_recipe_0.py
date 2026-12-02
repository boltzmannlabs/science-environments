# The KeyError 'huJ3p' is weird. Look at schema.py line ~1799 context to understand what name it looks up.
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
i = src.find("chain_to_msa[chain[\"name\"]]")
print(src[max(0,i-1500):i+300])
