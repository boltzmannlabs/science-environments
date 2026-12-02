import re
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
# find where sequences are iterated in parse_boltz_schema
i = src.find("def parse_boltz_schema")
seg = src[i:i+9000]
j = seg.find("for schema_sequence")
if j < 0:
    j = seg.find("sequences")
print(seg[j:j+2000])
