# Definitive structural check: secondary-structure/content and internal geometry sanity of the model.
# Compute CA-CA distance for consecutive residues (should be ~3.8 A) in both.
import numpy as np
def ca(path, chain, n=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=int(l[22:27].strip())
            res[rn]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)[:n]
    return np.array([res[k] for k in ks])
m=ca('results/structures/native_reference.pdb','A',123)
r=ca('inputs/6ppg.pdb','H',123)
dm=np.linalg.norm(np.diff(m,axis=0),axis=1)
dr=np.linalg.norm(np.diff(r,axis=0),axis=1)
print("model CA-CA consecutive: mean",round(dm.mean(),2),"min",round(dm.min(),2),"max",round(dm.max(),2))
print("ref CA-CA consecutive: mean",round(dr.mean(),2),"min",round(dr.min(),2),"max",round(dr.max(),2))
# end-to-end
print("model span:", round(float(np.linalg.norm(m[0]-m[-1])),1), "ref:", round(float(np.linalg.norm(r[0]-r[-1])),1))
