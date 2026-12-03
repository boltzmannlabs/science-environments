# Look at where protein chain "msa" gets set — line 1082-1308. The protein dict has "msa": msa_id (None here).
# KeyError 'huJ3p' — chain["name"] is 'huJ3p'?? That's odd: 'huJ3parent' truncated to 6 chars?
# Check line 1300-1308 region and the msa variable assignment.
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
i = src.find("def process_protein")
if i < 0:
    i = src.find('"protein"')
# find where msa is computed per entity
import re
for m in re.finditer(r"msa\s*=", src[:60000]):
    s = max(0, m.start()-150)
    print(src[s:m.end()+120].replace("\n", " | ")[:300])
    print("---")
