src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
i = src.find("def parse_boltz_schema")
seg = src[i:i+14000]
j = seg.find("items_to_group")
# find where new chain ids are minted for grouped items
k = seg.find("group")
print(seg[j:j+3000])
