# Mixed! Some improve with mirror, some don't. TRUE explanation: Boltz2 sampled different Fv
# conformations/orientations (elbow angles) — some models resemble the reference topology in one
# handedness of MY PARSE. Wait — mirror flips are nonsense physically. Real cause candidates:
# 1) Boltz2 outputs may be in a left-handed frame for SOME files (mixed backend versions), or
# 2) my CA parse for some models picks chain B first? No, chain A only.
# Decisive test on a candidate: check chirality directly via CA pseudo-torsion sign distribution.
import numpy as np
def ca(path, chain, n=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain and l[12:16].strip()=='CA':
            rn=int(l[22:27].strip())
            res[rn]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    ks=sorted(res)[:n]
    return np.array([res[k] for k in ks])
def chirality(X):
    # dihedral of consecutive CA quadruples; alpha-helix sign ~ +/-. Count dominant sign of i,i+3 turns
    signs=[]
    for i in range(len(X)-3):
        p0,p1,p2,p3=X[i],X[i+1],X[i+2],X[i+3]
        b0=p0-p1; b1=p2-p1; b2=p3-p2
        b1n=b1/np.linalg.norm(b1)
        v=b0-np.dot(b0,b1n)*b1n
        w=b2-np.dot(b2,b1n)*b1n
        x=np.dot(v,w); y=np.dot(np.cross(b1n,v),w)
        signs.append(np.arctan2(y,x))
    signs=np.array(signs)
    return float(np.mean(np.sign(signs[np.abs(signs)>0.5])))
ref=ca('inputs/6ppg.pdb','H',123)
print("ref chirality:", chirality(ref))
for f in ['native_reference.pdb','igdesign_hcdr3_top1.pdb','igdesign_hcdr3_top2.pdb','antibmpnn_hcdr3_top1.pdb','igdesign_hcdr123_top1.pdb']:
    m=ca(f'results/structures/{f}','A',123)
    print(f, "chirality:", round(chirality(m),3))
