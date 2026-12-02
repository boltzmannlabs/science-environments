import json, numpy as np
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
NATIVE='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
AA3TO1={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
freeze=json.load(open(NEW+'/runs/s4_freeze/freeze_manifest.json'))
def parse(path):
    out=[]
    for l in open(path):
        if l.startswith('ATOM'):
            out.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return out
nat=parse(NATIVE); fold=parse(NEW+'/runs/s7_csp/smoke/5bv7.pdb')
seen={}
for a in nat:
    if a[0]=='C' and a[1] in H3: seen.setdefault(a[1],a[3])
h3_nat=''.join(AA3TO1.get(seen.get(k,'XXX'),'X') for k in H3)
natH3atoms={}
for a in nat:
    if a[0]=='C' and a[1] in H3: natH3atoms.setdefault(a[1],[]).append(a[4])
ag=np.array([a[4] for a in nat if a[0]=='A'])
contact_idx=[]
for i,k in enumerate(H3):
    dmin=float(min(np.linalg.norm(ag-p,axis=1).min() for p in natH3atoms[k]))
    if dmin<6.6: contact_idx.append(i)
print('native H3:',h3_nat,'| contacts:',len(contact_idx))
foldH3={a[1]:a[4] for a in fold if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
natH3ca={a[1]:a[4] for a in nat if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
common=[k for k in H3 if k in foldH3 and k in natH3ca]
print('common H3 CAs:',len(common))
H3s=set(H3)
fwf={(a[0],a[1]):a[4] for a in fold if a[0] in 'CB' and a[2]=='CA' and not (a[0]=='C' and a[1] in H3s)}
fwn={(a[0],a[1]):a[4] for a in nat if a[0] in 'CB' and a[2]=='CA' and not (a[0]=='C' and a[1] in H3s)}
keys=[k for k in fwf if k in fwn]
print('framework CA pairs:',len(keys))
fvf=np.array([a[4] for a in fold if a[0] in 'CB' and a[2]=='CA']); fvn=np.array([a[4] for a in nat if a[0] in 'CB' and a[2]=='CA'])
ep3a=float(np.sqrt(((fvf-fvn)**2).sum(1).mean())) if fvf.shape==fvn.shape else None
P3=np.array([foldH3[k] for k in H3]); Q3=np.array([natH3ca[k] for k in H3])
ep3c=float(np.sqrt(((P3-Q3)**2).sum(1).mean()))
Pc,Qc=P3.mean(0),Q3.mean(0)
U,S,Vt=np.linalg.svd((P3-Pc).T@(Q3-Qc))
dd=np.sign(np.linalg.det(U@Vt)); R=U@np.diag([1,1,dd])@Vt
comf=np.array([a[4] for a in fold if a[2]=='CA']); comn=np.array([a[4] for a in nat if a[2]=='CA'])
print('complex CA counts:',len(comf),len(comn))
comf_t=(R@(comf-Pc).T).T+Qc
ep3b=float(np.sqrt(((comf_t-comn)**2).sum(1).mean())) if comf.shape==comn.shape else None
print('EP3a %.3f EP3b %.3f EP3c %.3f'%(ep3a,ep3b,ep3c))
# TM-score Fv (merged chain)
def tm_of(P,Q):
    Pc2,Qc2=P.mean(0),Q.mean(0)
    U2,S2,Vt2=np.linalg.svd((P-Pc2).T@(Q-Qc2))
    d2=np.sign(np.linalg.det(U2@Vt2)); R2=U2@np.diag([1,1,d2])@Vt2
    X=(R2@(P-Pc2).T).T+Qc2
    d0=max(0.5,1.24*(len(Q)**0.34-15**0.34))
    dist=np.sqrt(((X-Q)**2).sum(1))
    return float((1/(1+(dist/d0)**2)).sum()/len(Q))
# order fold/native Fv CA by (chain,resnum) for pairing
def ordered_fv(d):
    h=[(int(''.join(c for c in a[1] if c.isdigit())),a[1],a[4]) for a in d if a[0]=='C' and a[2]=='CA']
    l=[(int(''.join(c for c in a[1] if c.isdigit())),a[1],a[4]) for a in d if a[0]=='B' and a[2]=='CA']
    h.sort(key=lambda t:(t[0],t[1])); l.sort(key=lambda t:(t[0],t[1]))
    return np.array([t[2] for t in h]+[t[2] for t in l])
A=ordered_fv(fold); Bm=ordered_fv(nat)
print('ordered Fv CA:',len(A),len(Bm))
tm=tm_of(A,Bm) if len(A)==len(Bm) else None
print('EP4 TMscore_fv: %.4f'%tm)
# EP5 bb lDDT (Fv)
def lddt_bb(P,Q):
    Da=np.linalg.norm(P[:,None]-P[None],axis=-1); Db=np.linalg.norm(Q[:,None]-Q[None],axis=-1)
    mask=(Da<15.0)&~np.eye(len(Da),dtype=bool)
    diff=np.abs(Db-Da)
    thr=0.5+(Da>=15.0)*1.0+(Da>=30.0)*1.0
    return float(((diff<=thr)&mask).sum()/mask.sum())
fvfbb=np.array([a[4] for a in fold if a[0] in 'CB' and a[2] in ('N','CA','C','O')])
fvnbb=np.array([a[4] for a in nat if a[0] in 'CB' and a[2] in ('N','CA','C','O')])
ld=lddt_bb(fvnbb,fvfbb) if fvfbb.shape==fvnbb.shape else None
print('EP5 lDDT_fv_bb: %.4f'%ld)
json.dump({'ep3a':ep3a,'ep3b':ep3b,'ep3c':ep3c,'tm':tm,'lddt_bb':ld,'contact_idx':contact_idx,'h3_nat':h3_nat,'n_fw_pairs':len(keys)},open(NEW+'/runs/s5_eval/struct_shared.json','w'),indent=1) if __import__('os').path.isdir(NEW+'/runs/s5_eval') else print('mkdir needed')
import os; os.makedirs(NEW+'/runs/s5_eval',exist_ok=True)
json.dump({'ep3a':ep3a,'ep3b':ep3b,'ep3c':ep3c,'tm':tm,'lddt_bb':ld,'contact_idx':contact_idx,'h3_nat':h3_nat,'n_fw_pairs':len(keys)},open(NEW+'/runs/s5_eval/struct_shared.json','w'),indent=1)
print('saved')
