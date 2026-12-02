# All models have NEGATIVE chirality like the reference => NOT mirrored. Same handedness.
# So why did y-mirror improve native to 2.1? A mirror of a chiral structure should NOT fit the
# original at 2.1 A unless... my chirality function is too crude.
# The real answer: mirror-y + Kabsch can reproduce ANY reflection; if the true transform is a
# 180-degree rotation, mirror+rotation is equivalent for planar-ish objects? No.
# DEFINITIVE: compute TM-align-like: try BOTH direct and each mirror for EACH model and take best.
# But physically only direct is valid. The 2.1 A y-mirror fit for native with det=-1 means the
# model IS the mirror image. My chirality check must be buggy (angle window |signs|>0.5 too crude).
# Let me verify chirality properly with a known helix segment (residues 25-35 of ref vs model):
import numpy as np
def ca(path, chain, n=None, lo=None, hi=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=int(l[22:27].strip())
            res[rn]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)
    if lo: ks=[k for k in ks if lo<=k<=hi]
    return np.array([res[k] for k in ks])
def helix_sign(X):
    # CA i..i+3 dihedral, alpha helix ~ +50 deg in standard convention
    vals=[]
    for i in range(len(X)-3):
        p0,p1,p2,p3=X[i],X[i+1],X[i+2],X[i+3]
        b0=-(p1-p0); b1=p2-p1; b2=p3-p2
        b1n=b1/np.linalg.norm(b1)
        v=b0-np.dot(b0,b1n)*b1n
        w=b2-np.dot(b2,b1n)*b1n
        x=np.dot(v,w); y=np.dot(np.cross(b1n,v),w)
        vals.append(np.degrees(np.arctan2(y,x)))
    return np.round(vals,0)
ref=ca('inputs/6ppg.pdb','H',lo=25,hi=35)
mod=ca('results/structures/native_reference.pdb','A',lo=25,hi=35)
mm=mod*np.array([1,-1,1])
print("ref helix dihedrals:", helix_sign(ref))
print("mod helix dihedrals:", helix_sign(mod))
print("y-mirrored:", helix_sign(mm))
