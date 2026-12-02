# The protein dict carries msa: None from our fasta (msa_id None). chain_to_msa[name] = msa (int 0)...
# KeyError 'huJ3p' — hmm 'huJ3parent' would appear fully. Unless... the parse loop reads items[entity_type]['id'] 
# and our molecule dict passes id = chain_id = 'huJ3parent'. KeyError shows 'huJ3p'. 
# Something truncates. Look at chain creation code around 'name' key assignments (asym_id / sym_count).
import re
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
for m in re.finditer(r'"name":', src):
    s = max(0, m.start()-200)
    seg = src[s:m.end()+200].replace("\n", " | ")
    print(seg[:380])
    print("---")
