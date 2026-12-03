import re
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
# chain entries construction
for m in re.finditer(r'chain_data\.append|chains\[', src):
    s = max(0, m.start()-400)
    seg = src[s:m.end()+500]
    print(seg[:900])
    print("="*60)
