import json, glob
import numpy as np
from collections import Counter
# interface pair counts for the best Protenix sample (seed_102 sample_0, iptm 0.166) and consensus across all 15
best=None; bestv=-1
for p in glob.glob("protenix_ref/ref/seed_*/predictions/*sample_*.pdb"):
    j=p.replace(".pdb","").replace("predictions/","predictions/").rsplit("_sample_",1)
    jso=glob.glob(p.replace(".pdb","*confidence*.json").replace("_sample_","_summary_confidence_sample_"))
    if not jso: continue
    d=json.load(open(jso[0]))
    if d["iptm"]>bestv: bestv=d["iptm"]; best=p
print("best protenix sample:", best, "iptm", round(bestv,4))
def parse(p):
    res={}
    for l in open(p):
        if l.startswith("ATOM"):
            ch=l[21]; rs=int(l[22:26]); nm=l[12:16].strip()
            if nm=="CA": res[(ch,rs)]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return res
def pairs(res, cutoff=6.0):
    ab=[k for k in res if k[0] in "AB"]; ag=[k for k in res if k[0] not in "AB"]
    return [(k1,k2) for k1 in ab for k2 in ag if np.linalg.norm(res[k1]-res[k2])<cutoff]
res=parse(best); pr=pairs(res)
print("best-sample interface: pairs", len(pr), "paratope res", len({x[0] for x in pr}), "epitope res", len({x[1] for x in pr}))
# chain naming in protenix output?
ch=Counter(k[0] for k in res)
print("chains:", dict(ch))
# consensus across all 15 samples
allp=[]
for p in sorted(glob.glob("protenix_ref/ref/seed_*/predictions/*sample_*.pdb")):
    allp.append(set(pairs(parse(p))))
union=set().union(*allp)
cons={f"{a[0]}{a[1]:03d}|{b[0]}{b[1]:03d}": sum((a,b) in s for s in allp)/len(allp) for (a,b) in union}
n5=sum(1 for v in cons.values() if v>=0.99); n3=sum(1 for v in cons.values() if v>=0.6)
print(f"15-sample consensus: union {len(union)} pairs, in>=3/5 seeds-ish: {n3}, in all: {n5}")
json.dump({"best_sample":best,"iptm":bestv,"interface_pairs_best":len(pr),
           "consensus_union":len(union),"pairs_in_all_15":n5,"pairs_in_ge60pct":n3,
           "chains":dict(ch)}, open("protenix_w4_summary.json","w"), indent=2)
