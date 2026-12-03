# Simplest theory: chain name length limit? 'huJ3parent' is 10 chars, KeyError shows 'huJ3p' (5 chars).
# Actually maybe the msa generation truncated? Or... wait, maybe the fasta parser splits the record id
# differently: SeqIO id 'huJ3parent|protein' -> header ['huJ3parent', 'protein']; chain_id 'huJ3parent'.
# Then protein molecule id = 'huJ3parent'. In parse_boltz_schema, items come from ... check how sequences list is grouped into items.
src = open("/home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/schema.py").read()
i = src.find("items = ")
while i >= 0:
    print(src[max(0,i-300):i+300].replace("\n"," | ")[:600])
    print("====")
    i = src.find("items = ", i+1)
    if i > 60000: break
