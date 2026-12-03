# Contact overlap 0.952 = SAME fold, same topology. But rigid Kabsch gives 9-12 A???
# => The model must be a MIRRORED/handedness-flipped structure! Contact maps are mirror-invariant.
# Earlier reflection-allowed SVD test gave 10.9 (but that test still enforced proper via my det fix -> no,
# I computed R=U@Vt WITHOUT det correction there and still 10.9). Hmm.
# Wait: mirror test through SVD reflection should have caught it. Unless the difference is a PERIODIC
# translation issue in my full_kabsch_apply - let me recheck the analyzer's full_kabsch_apply for a bug:
# In analyze_boltz2.py I had a placeholder line: P0, Q0 = R_p - Pc, R_p*0+(R_p-Pc)*0  -> then reassigned.
# Then: FVt = full_kabsch_apply(FV, refFV, fit_mask). Looks ok.
# But NOTE: the 'kabsch' function defined just above was called first: FVt = kabsch(FV[fit_mask], refFV[fit_mask])
# then overwritten. Fine.
# Let me test SVD reflection PROPERLY here (allow det=-1):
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
def fw(n):
    mask=np.ones(n,bool)
    for s,e in [(26,33),(51,58),(97,112)]: mask[s-1:e]=False
    return mask
fm=fw(123)
P,Q=m[fm],r[fm]
Pc,Qc=P.mean(0),Q.mean(0)
U,S,Vt=np.linalg.svd((P-Pc).T@(Q-Qc))
R=U@Vt  # reflection allowed
print("det(R):",round(float(np.linalg.det(R)),3))
mt=(R@(m-Pc).T).T+Qc
dev=np.linalg.norm(mt-r,axis=1)
print("reflection-allowed fw RMSD:",round(float(np.sqrt((dev[fm]**2).mean())),3))
# mirror the model in x then fit
mm=m*np.array([-1,1,1])
P2=mm[fm]
U,S,Vt=np.linalg.svd((P2-P2.mean(0)).T@(r[fm]-r[fm].mean(0)))
R2=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt
mt2=(R2@(mm-P2.mean(0)).T).T+r[fm].mean(0)
dev2=np.linalg.norm(mt2-r,axis=1)
print("x-mirrored fw RMSD:",round(float(np.sqrt((dev2[fm]**2).mean())),3))
