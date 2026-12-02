# Compare CA-only RMSD and per-residue deviation pattern to localize the mismatch
import numpy as np
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def ca(path, chain, n=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=l[22:27]
            res[int("".join(c for c in rn if c.isdigit()))]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)[:n]
    return np.array([res[k] for k in ks])
m=ca('results/structures/native_reference.pdb','A',123)
r=ca('inputs/6ppg.pdb','H',123)
def fw(n):
    mask=np.ones(n,bool)
    for s,e in [(26,33),(51,58),(97,112)]: mask[s-1:e]=False
    return mask
fm=fw(123)
Pc,Qc=m[fm].mean(0),r[fm].mean(0)
P0,Q0=m[fm]-Pc,r[fm]-Qc
V,S,Wt=np.linalg.svd(P0.T@Q0)
d=np.sign(np.linalg.det(V@Wt))
R=V@np.diag([1,1,d])@Wt
mt=(R@(m-Pc).T).T+Qc
dev=np.linalg.norm(mt-r,axis=1)
print("CA-only framework RMSD:", round(float(dev[fm].mean()**0.5*0+np.sqrt((dev[fm]**2).mean())),3))
print("per-residue dev (CA) first 40:", np.round(dev[:40],1).tolist())
print("dev 100-123:", np.round(dev[100:123],1).tolist())
# radius of gyration comparison
print("Rg model:", round(float(np.sqrt(((m-m.mean(0))**2).sum(1).mean())),1), "Rg ref:", round(float(np.sqrt(((r-r.mean(0))**2).sum(1).mean())),1))
