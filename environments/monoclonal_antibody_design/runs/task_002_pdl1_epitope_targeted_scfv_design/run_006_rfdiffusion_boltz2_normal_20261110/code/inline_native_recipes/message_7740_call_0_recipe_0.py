import csv, os, json
from collections import defaultdict
OUT = "/home/boltzmann10/.sci/cache/scratch/rfantibody_out"
LINKER = "GGGGSGGGGSGGGGS"
framework_vh = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
framework_vl = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"

# Parse both MPNN CSVs
candidates = defaultdict(dict)
for grp in ["0","1"]:
    with open(f"{OUT}/ab_des_output_{grp}_mpnn.csv") as f:
        for row in csv.DictReader(f):
            tag = row["tag"]  # e.g. ab_des_output_0_dldesign_0_H
            parts = tag.split("_")
            desig = [p for p in parts if p.startswith("dldesign")][0]
            chain = row["chain"]  # Heavy_chain / Light_chain
            key = f"rf_{grp}_{desig}"
            if chain=="Heavy_chain": candidates[key]["vh"]=row["sequence"]; candidates[key]["vh_score"]=row["score"]
            else: candidates[key]["vl"]=row["sequence"]; candidates[key]["vl_score"]=row["score"]
print("num candidates:", len(candidates))
# Check lengths
lens = {}
for k,v in candidates.items():
    lens.setdefault("vh",[]).append(len(v["vh"])); lens.setdefault("vl",[]).append(len(v["vl"]))
print("VH lens:", sorted(set(lens["vh"])), "VL lens:", sorted(set(lens["vl"])))
# Save candidates
rows=[]
for k,v in sorted(candidates.items()):
    scfv = v["vh"]+LINKER+v["vl"]
    rows.append({"id":k,"vh":v["vh"],"vl":v["vl"],"scfv":scfv,"vh_score":v.get("vh_score"),"vl_score":v.get("vl_score"),"scfv_len":len(scfv)})
with open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json","w") as f:
    json.dump(rows,f,indent=1)
# Write FASTA
with open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.fasta","w") as f:
    for r in rows:
        f.write(f">{r['id']}\n{r['scfv']}\n")
print("saved", len(rows), "candidates")
# Show a sample: how much did CDRs change? (count differences in whole VH vs framework)
import difflib
for r in rows[:3]:
    dvh = sum(a!=b for a,b in zip(r["vh"],framework_vh))
    print(r["id"], "VH len", len(r["vh"]), "diff vs fw (min-len)", dvh)
