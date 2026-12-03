# Distance matrix correlation 0.9993!! Same internal distances to 0.07%... but rigid fit fails?
# That is mathematically IMPOSSIBLE for two congruent structures. => There must be a MIRROR.
# det was +1 in SVD because SVD already found the improper (reflection) as best "rotation" - and
# my det correction forced proper. The x-mirror test failed because mirror axis must be combined
# with rotation: mirroring then Kabsch IS the correct procedure... it gave 18.7. Hmm.
# Try ALL: mirror x, y, z then fit each:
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
    R=U@Vt  # allow reflection
    Pt=(R@(P-Pc).T).T+Qc
    return float(np.sqrt(((Pt-Q)**2).sum(1).mean())), float(np.linalg.det(R))
print("direct:", fit_rms(m,r))
for i,axis in enumerate('xyz'):
    mm=m.copy(); mm[:,i]*=-1
    print(f"mirror {axis}:", fit_rms(mm,r))
# Also test: maybe a PERIODIC wrap: coordinates near crystal boundary? No.
# What about a translation+wrap issue in writing? Check ref file column parse on a specific atom:
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H' and l[12:16].strip()=='CA' and l[22:27].strip()=='1':
        print("REF:",repr(l)); break
for l in open('results/structures/native_reference.pdb'):
    if l.startswith('ATOM') and l[21]=='A' and l[12:16].strip()=='CA' and l[22:27].strip()=='1':
        print("MOD:",repr(l)); break
