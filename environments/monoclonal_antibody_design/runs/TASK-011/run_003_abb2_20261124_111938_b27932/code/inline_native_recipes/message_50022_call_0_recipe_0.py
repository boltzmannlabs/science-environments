# Hypothesis: Boltz2 chain A might be the VL and B the VH? Verify chain B length 108 -> VL. Already saw A=123.
# Better hypothesis: the reference 6PPG Fv has a very different VH/VL orientation (elbow angle) vs predicted.
# Compute elbow-style check: fit VH separately and VL separately, then compare relative orientation.
import numpy as np
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def cab(path, chain, n):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=l[22:27]
            res[int("".join(c for c in rn if c.isdigit()))]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)[:n]
    return np.array([res[k] for k in ks])
mh=cab('results/structures/native_reference.pdb','A',123)
ml=cab('results/structures/native_reference.pdb','B',108)
rh=cab('inputs/6ppg.pdb','H',123)
rl=cab('inputs/6ppg.pdb','L',108)
def fit(P,Q):
    Pc,Qc=P.mean(0),Q.mean(0)
    U,S,Vt=np.linalg.svd((P-Pc).T@(Q-Qc))
    R=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
    return (R@(P-Pc).T).T+Qc
mh_t=fit(mh,rh); ml_t=fit(ml,rl)
print("VH self-fit RMSD:",round(float(np.sqrt(((mh_t-rh)**2).sum(1).mean())),2))
print("VL self-fit RMSD:",round(float(np.sqrt(((ml_t-rl)**2).sum(1).mean())),2))
# interface centroids after independent fits
print("VH centroid ref vs fitted-model:", rh.mean(0).round(1), mh_t.mean(0).round(1))
print("VL centroid ref vs fitted-model:", rl.mean(0).round(1), ml_t.mean(0).round(1))
