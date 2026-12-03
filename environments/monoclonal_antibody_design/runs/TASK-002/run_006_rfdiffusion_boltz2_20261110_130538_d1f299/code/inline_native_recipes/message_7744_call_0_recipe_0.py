import csv, re, json
from collections import defaultdict
OUT = "/home/boltzmann10/.sci/cache/scratch/rfantibody_out"
LINKER = "GGGGSGGGGSGGGGS"
candidates = defaultdict(dict)
pat = re.compile(r"ab_des_output_(\d+)_dldesign_(\d+)_([HL])$")
for grp in ["0","1"]:
    with open(f"{OUT}/ab_des_output_{grp}_mpnn.csv") as f:
        for row in csv.DictReader(f):
            m = pat.match(row["tag"])
            g, d, hl = m.group(1), m.group(2), m.group(3)
            key = f"rf{g}_d{d}"
            if hl=="H": candidates[key]["vh"]=row["sequence"]; candidates[key]["score"]=row["score"]
            else: candidates[key]["vl"]=row["sequence"]
print("num candidates:", len(candidates))
rows=[]
for k,v in sorted(candidates.items(), key=lambda x:(int(x[0][3]),int(x[0][5:]))):
    scfv = v["vh"]+LINKER+v["vl"]
    rows.append({"id":k,"vh":v["vh"],"vl":v["vl"],"scfv":scfv,"mpnn_score":v.get("score"),"scfv_len":len(scfv)})
with open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.json","w") as f:
    json.dump(rows,f,indent=1)
with open("/home/boltzmann10/.sci/cache/scratch/rfantibody_candidates.fasta","w") as f:
    for r in rows: f.write(f">{r['id']}\n{r['scfv']}\n")
print("saved", len(rows), "candidates; VH lens", sorted({len(r['vh']) for r in rows}), "VL lens", sorted({len(r['vl']) for r in rows}))
