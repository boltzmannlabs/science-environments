# Verify mirror-y hypothesis on ALL 13 models quickly (native + 12 candidates): fw fit after y-mirror
import numpy as np, os
def ca(path, chain, n=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=int(l[22:27].strip())
            res[rn]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)[:n]
    return np.array([res[k] for k in ks])
r=ca('inputs/6ppg.pdb','H',123)
def fit_rms(P,Q):
    Pc,Qc=P.mean(0),Q.mean(0)
    U,S,Vt=np.linalg.svd((P-Pc).T@(Q-Qc))
    R=U@Vt
    Pt=(R@(P-Pc).T).T+Qc
    return float(np.sqrt(((Pt-Q)**2).sum(1).mean()))
for f in sorted(os.listdir('results/structures')):
    m=ca(f'results/structures/{f}','A',123)
    mm=m.copy(); mm[:,1]*=-1
    print(f"{f:32s} direct {fit_rms(m,r):6.2f}  y-mirror {fit_rms(mm,r):6.2f}")
