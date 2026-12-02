# Deviation is periodic (low ~5-7 at intervals) => maybe register shift or handedness/mirror?
# Check: maybe 6PPG is NCS-related: the deposited AU has TWO fabs (H,L and B,A). The IL-17F contacts F for (H,L).
# My earlier contact analysis: Fab H vs Ag F: 198 pairs. So (H,L) is the F-bound fab. Fine.
# Test: align model to the OTHER fab (B,A)? No - sequences differ (B is 223).
# Test mirror (improper rotation) possibility:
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
# try alignment with SVD allowing reflection (no det correction)
Pc,Qc=m[fm].mean(0),r[fm].mean(0)
U,S,Vt=np.linalg.svd((m[fm]-Pc).T@(r[fm]-Qc))
R=U@Vt
mt=(R@(m-Pc).T).T+Qc
dev=np.linalg.norm(mt-r,axis=1)
print("reflection-allowed CA fw RMSD:", round(float(np.sqrt((dev[fm]**2).mean())),3))
# try reversed sequence mapping
mr=m[::-1]
Pc2,Qc2=mr[fm].mean(0),r[fm].mean(0)
U,S,Vt=np.linalg.svd((mr[fm]-Pc2).T@(r[fm]-Qc2))
R2=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
mt2=(R2@(mr-Pc2).T).T+Qc2
dev2=np.linalg.norm(mt2-r,axis=1)
print("reversed-map CA fw RMSD:", round(float(np.sqrt((dev2[fm]**2).mean())),3))
