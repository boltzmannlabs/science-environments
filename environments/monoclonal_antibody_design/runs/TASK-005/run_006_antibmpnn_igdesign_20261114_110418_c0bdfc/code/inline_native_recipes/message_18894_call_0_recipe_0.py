import json, glob
import numpy as np
from Bio.PDB import MMCIFParser
from collections import Counter
def load(p):
    s=MMCIFParser(QUIET=True).get_structure("m", p)
    res={}
    for ch in s[0]:
        cid=ch.id
        for r in ch:
            try: ca=r["CA"].get_vector()
            except KeyError: continue
            res[(cid, r.id[1])]=np.array(ca)
    return res
def pairs(res, cutoff=6.0):
    ab=[k for k in res if k[0] in ("A","B")]; ag=[k for k in res if k[0] not in ("A","B")]
    return [(k1,k2) for k1 in ab for k2 in ag if np.linalg.norm(res[k1]-res[k2])<cutoff]
best=None; bestv=-1; conf={}
for p in sorted(glob.glob("protenix_ref/ref/seed_*/predictions/ref_sample_*.cif")):
    j=p.replace("ref_sample_","ref_summary_confidence_sample_").replace(".cif",".json")
    d=json.load(open(j)); conf[p]=d["iptm"]
    if d["iptm"]>bestv: bestv=d["iptm"]; best=p
print("best:", best, round(bestv,4), "| all iptm range:", round(min(conf.values()),3), "-", round(max(conf.values()),3))
res=load(best); pr=pairs(res)
print("chains:", {c:sum(1 for k in res if k[0]==c) for c in {k[0] for k in res}})
print("best-sample interface pairs:", len(pr), "paratope:", len({x[0] for x in pr}), "epitope:", len({x[1] for x in pr}))
allp=[set(pairs(load(p))) for p in sorted(glob.glob("protenix_ref/ref/seed_*/predictions/ref_sample_*.cif"))]
union=set().union(*allp)
dist=Counter(round(sum((a,b) in s for s in allp)/len(allp),1) for a,b in union)
print("persistence histogram (frac->n):", dict(sorted(dist.items())))
json.dump({"engine":"protenix local, 3 seeds x 5 samples","iptm_range":[min(conf.values()),max(conf.values())],
 "best_sample":best,"best_iptm":bestv,"best_interface_pairs":len(pr),
 "paratope_residues":sorted({f"{a[0]}{a[1]}" for a,b in pr}),"epitope_residues":sorted({f"{b[0]}{b[1]}" for a,b in pr}),
 "consensus_union_pairs":len(union),"persistence_histogram":{str(k):v for k,v in sorted(dist.items())}},
 open("protenix_w4_summary.json","w"), indent=2)
print("wrote protenix_w4_summary.json")
