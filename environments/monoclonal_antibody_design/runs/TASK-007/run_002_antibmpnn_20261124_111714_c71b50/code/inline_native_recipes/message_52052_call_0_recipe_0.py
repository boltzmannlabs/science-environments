# chain_to_msa is built from MSA entries. 'huJ3p' suggests the chain name was truncated somewhere — maybe msa node used a truncated name.
# Search how chain_to_msa is populated.
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
i = src.find("chain_to_msa")
first = src.find("chain_to_msa =")
print(src[max(0,first-800):first+600])
