# Reference is contiguous. Model is contiguous. Both same sequence. Single-domain fit 9-12A.
# Check task_015's actual reference handling: their analyzer sorted by "resnum" with insertions... 
# Wait - maybe the ISSUE is my parse sorts by int(resnum) but PDB key l[22:27] includes chain? No.
# Let me just compute TM-score-like: try fitting residues 1-30 only.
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
for lo,hi in [(1,25),(25,50),(50,75),(75,100),(100,123)]:
    print(f"res {lo}-{hi}:", round(fit_rms(m[lo-1:hi],r[lo-1:hi]),2))
