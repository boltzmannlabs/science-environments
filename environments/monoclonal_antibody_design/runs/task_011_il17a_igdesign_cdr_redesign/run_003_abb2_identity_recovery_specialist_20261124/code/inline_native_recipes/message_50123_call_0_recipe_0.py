# Contact overlap 0.95 but best rigid fit 5.6 over 1/3 of residues. This means large-scale internal
# reorganization (domain swap of H1/H2 pairing?) OR the model VH is split around a different axis.
# Inspect where inliers lie:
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
Pc,Qc=m.mean(0),r.mean(0)
U,S,Vt=np.linalg.svd((m-Pc).T@(r-Qc))
R=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
mt=(R@(m-Pc).T).T+Qc
dev=np.linalg.norm(mt-r,axis=1)
low=np.where(dev<6)[0]
print("low-dev residue ranges:", np.split(low, np.where(np.diff(low)>3)[0]+1))
# VH domain has two beta sheets; maybe model has a different sheet register (still same contacts).
# Check strand directions: correlate distance matrices
Dm=np.linalg.norm(m[:,None]-m[None,:],axis=-1)
Dr=np.linalg.norm(r[:,None]-r[None,:],axis=-1)
print("distance-matrix correlation:", round(float(np.corrcoef(Dm.flatten(),Dr.flatten())[0,1]),4))
