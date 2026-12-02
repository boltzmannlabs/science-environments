# Direct Kabsch det check again carefully with proper formula (cross-dot order matters):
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
def fit(P,Q,reflect=False):
    Pc,Qc=P.mean(0),Q.mean(0)
    H=(P-Pc).T@(Q-Qc)
    U,S,Vt=np.linalg.svd(H)
    d=-1.0 if reflect else np.sign(np.linalg.det(Vt.T@U.T))
    R=Vt.T@np.diag([1,1,d])@U.T
    Pt=(R@(P-Pc).T).T+Qc
    return float(np.sqrt(((Pt-Q)**2).sum(1).mean())), float(np.linalg.det(R))
print("proper:", fit(m,r))
print("reflect:", fit(m,r,reflect=True))
