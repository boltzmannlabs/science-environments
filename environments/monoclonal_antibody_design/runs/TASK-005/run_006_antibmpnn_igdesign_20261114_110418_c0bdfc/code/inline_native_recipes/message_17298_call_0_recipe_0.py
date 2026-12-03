import numpy as np
from collections import defaultdict
def parse(p):
    res=defaultdict(dict)
    for l in open(p):
        if l.startswith("ATOM"):
            ch=l[21]; rs=int(l[22:26]); nm=l[12:16].strip()
            res[(ch,rs)][nm]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return res
res=parse("ref_ternary.pdb")
vh=[k for k in res if k[0]=="A"]; vl=[k for k in res if k[0]=="B"]; ag=[k for k in res if k[0]=="C"]
def mind(r1,r2):
    m=9e9
    for k1 in r1:
        for nm,x in res[k1].items():
            for k2 in r2:
                for nm2,y in res[k2].items():
                    d=np.linalg.norm(x-y)
                    if d<m: m=d; pair=(k1,nm,k2,nm2,d)
    return m,pair
m1,p1=mind(vh,ag); m2,p2=mind(vl,ag)
print("VH-AG min", round(m1,2), p1)
print("VL-AG min", round(m2,2), p2)
