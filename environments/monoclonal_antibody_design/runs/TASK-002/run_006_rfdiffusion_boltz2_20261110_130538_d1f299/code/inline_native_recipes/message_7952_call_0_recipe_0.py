import csv, json
cands = json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))
seqmap = {r["id"]: r for r in cands}
short = ["rf1_d5","rf1_d2","rf1_d3","rf0_d5","rf0_d0"]
with open("/home/boltzmann10/.sci/cache/scratch/task002_inputs/antibody_properties.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["seq_id","Heavy_chain","Light_chain"])
    for cid in short: w.writerow([cid, seqmap[cid]["vh"], seqmap[cid]["vl"]])
print("wrote", short)
json.dump({"shortlist":short}, open("/home/boltzmann10/.sci/cache/scratch/task002_inputs/shortlist.json","w"))
