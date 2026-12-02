# Model geometry is protein-like. Same sequence. Yet no alignment below 9A.
# Decisive test: compare BOTH orientations of beta strands via contact map overlap (alignment-free).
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
def cmap(X,cut=10.0):
    D=np.linalg.norm(X[:,None]-X[None,:],axis=-1)
    return D<cut
cm, cr = cmap(m), cmap(r)
# also reversed model contact map
cmr = cmap(m[::-1])
print("contact overlap fwd:", round((cm&cr).sum()/max((cm|cr).sum(),1),3))
print("contact overlap rev:", round((cmr&cr).sum()/max((cmr|cr).sum(),1),3))
# random baseline
rng=np.random.default_rng(0)
X=rng.random((123,3))*30
print("random baseline:", round((cmap(X)&cr).sum()/max((cmap(X)|cr).sum(),1),3))
