import json
res = json.load(open("/home/boltzmann10/.sci/cache/scratch/boltz2_task002/analysis.json"))
cands = json.load(open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json"))
seqmap = {r["id"]: r for r in cands}
# Rank: require hotspot engagement; score = ipTM + hotspot coverage - ipDE penalty - clashes penalty
for cid, r in res.items():
    hotcov = len(r["hotspot_residues_touched"])
    r["score"] = round(r["ipTM"]*1.0 + hotcov*0.08 - r["ipDE"]*0.03 - r["clashes"]*0.01, 3)
ranked = sorted(res.items(), key=lambda x:-x[1]["score"])
for cid, r in ranked: print(cid, r["score"], "ipTM", r["ipTM"], "hotres", r["hotspot_residues_touched"], "ipDE", r["ipDE"], "clashes", r["clashes"])
# shortlist: top 5 by score + rf0_d0 (high ipTM but off-epitope, reported separately)
short = [cid for cid,_ in ranked[:5]] + (["rf0_d0"] if "rf0_d0" not in ranked[:5] else [])
print("SHORTLIST:", short)
# Build platform Antibody_Prediction CSV
import csv
with open("/home/boltzmann10/.sci/cache/scratch/task002_inputs/antibody_properties.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["seq_id","Heavy_chain","Light_chain"])
    for cid in short:
        w.writerow([cid, seqmap[cid]["vh"], seqmap[cid]["vl"]])
print("wrote antibody_properties.csv with", len(short))
json.dump({"shortlist":short,"ranked":[[c,r] for c,r in ranked]}, open("/home/boltzmann10/.sci/cache/scratch/task002_inputs/shortlist.json","w"), indent=1)
