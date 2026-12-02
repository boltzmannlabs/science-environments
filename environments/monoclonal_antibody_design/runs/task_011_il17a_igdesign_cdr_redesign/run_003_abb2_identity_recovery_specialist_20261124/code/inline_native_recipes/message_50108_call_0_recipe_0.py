# det(R)=1.0, so proper rotation CAN superpose them but RMSD stays 10.9?! That contradicts contact overlap 0.95.
# UNLESS: the fit region differs (I fit fw here but earlier contact map used ALL pairs incl CDRs).
# Try: fit on ALL 123 residues (not just framework):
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
def fit_rms(P,Q):
    Pc,Qc=P.mean(0),Q.mean(0)
    U,S,Vt=np.linalg.svd((P-Pc).T@(Q-Qc))
    R=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
    Pt=(R@(P-Pc).T).T+Qc
    return float(np.sqrt(((Pt-Q)**2).sum(1).mean()))
print("all-residue VH fit RMSD:", round(fit_rms(m,r),3))
# iterate: fit on residues with dev<8 after first pass (prune outliers)
def robust_fit(P,Q,iters=5,cut=8.0):
    mask=np.ones(len(P),bool)
    for _ in range(iters):
        Pc,Qc=P[mask].mean(0),Q[mask].mean(0)
        U,S,Vt=np.linalg.svd((P[mask]-Pc).T@(Q[mask]-Qc))
        R=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
        Pt=(R@(P-Pc).T).T+Qc
        dev=np.linalg.norm(Pt-Q,axis=1)
        mask=dev<cut
        print("  inliers:",mask.sum(),"rmsd_inliers:",round(float(np.sqrt((dev[mask]**2).mean())),3))
    return Pt,mask
Pt,mask=robust_fit(m,r)
