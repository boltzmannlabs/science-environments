# Direct Kabsch test on native control framework only - is the fit itself poor?
import numpy as np
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
BB=['N','CA','C','O']
def mat(path, chain, n=None):
    res={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==chain:
            rn=l[22:27]; resn=l[17:20].strip()
            if resn not in T2O: continue
            a=l[12:16].strip()
            if a not in BB: continue
            res.setdefault(rn,{})[a]=(float(l[30:38]),float(l[38:46]),float(l[46:54]))
    keys=sorted(res.keys(), key=lambda k:int(k.strip() or 0))
    if n: keys=keys[:n]
    out=[]
    for k in keys:
        for a in BB: out.append(res[k][a])
    return np.array(out), [''.join(sorted(res[k].keys())) for k in keys]
mA,_=mat('results/structures/native_reference.pdb','A',123)
mB,_=mat('results/structures/native_reference.pdb','B',108)
rA,_=mat('inputs/6ppg.pdb','H',123)
rB,_=mat('inputs/6ppg.pdb','L',108)
print("shapes:",mA.shape,rA.shape)
# align VH alone on framework
def fw(n):
    m=np.ones(n,bool)
    for s,e in [(26,33),(51,58),(97,112)]: m[s-1:e]=False
    return np.repeat(m,4)
def fit_rmsd(P,Q,mask):
    Pc,Qc=P[mask].mean(0),Q[mask].mean(0)
    P0,Q0=P[mask]-Pc,Q[mask]-Qc
    V,S,Wt=np.linalg.svd(P0.T@Q0)
    d=np.sign(np.linalg.det(V@Wt))
    R=V@np.diag([1,1,d])@Wt
    Pt=(R@(P-Pc).T).T+Qc
    return float(np.sqrt(((Pt[mask]-Q[mask])**2).sum(1).mean())), Pt
fwm=fw(123)
r,Pt=fit_rmsd(mA,rA,fwm)
print("VH-only framework RMSD (native control):", round(r,3))
# VL alone
def fwl(n):
    m=np.ones(n,bool)
    for s,e in [(24,34),(50,56),(89,97)]: m[s-1:e]=False
    return np.repeat(m,4)
r2,Pt2=fit_rmsd(mB,rB,fwl(108))
print("VL-only framework RMSD:", round(r2,3))
