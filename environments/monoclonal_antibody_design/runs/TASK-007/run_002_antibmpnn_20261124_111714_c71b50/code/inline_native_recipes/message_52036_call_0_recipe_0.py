# Look at parse_fasta for the correct header semantics in this boltz version (2.2.1)
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/fasta.py").read()
print(src[src.find("chain_id, entity_type = header[:2]"):src.find("chain_id, entity_type = header[:2]")+1800])
