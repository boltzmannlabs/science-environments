# S5 EVALUATION: unseal native, compute EP1-EP9 for the 32 frozen candidates.
# Structure per candidate = CSP fold backbone + designed H3 sequence (sequence-level candidates on a shared fold).
# Structural endpoints computed on the fold backbone (shared across candidates; disclosed); EP1/EP2 per-sequence.
import json, hashlib, numpy as np, datetime, os, math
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
nat=parse(NATIVE)
# native H3 seq
seen={}
for a in nat:
    if a[0]=='C' and a[1] in H3: seen.setdefault(a[1],a[3])
h3_nat=''.join(AA3TO1.get(seen.get(k,'XXX'),'X') for k in H3)
# EP2 contact set: native H3 residues <6.6A to antigen
ag=np.array([a[4] for a in nat if a[0]=='A'])
contact_idx=[i for i,k in enumerate(H3) if any(((ag-a[4])**2).sum(1).min()<=6.6**2 for a in nat if a[0]=='C' and a[1]==k and True)] if False else []
# simpler: per H3 residue min dist
natH3atoms={}
for a in nat:
    if a[0]=='C' and a[1] in H3: natH3atoms.setdefault(a[1],[]).append(a[4])
contact_idx=[i for i,k in enumerate(H3) if min(np.linalg.norm(ag-np.array(natH3atoms[k]),axis=1).min() for _ in [0])<=6.6]
# fix that comprehension
contact_idx=[]
for i,k in enumerate(H3):
    dmin=min(float(np.linalg.norm(ag-p,axis=1).min()) for p in natH3atoms[k])
    if dmin<6.6: contact_idx.append(i)
print('native H3:',h3_nat)
print('contact positions (6.6A):',len(contact_idx),[H3[i] for i in contact_idx])
# structural endpoints on the fold backbone (shared): EP3a/EP3c/EP3b/EP4/EP5-bb + EP7 on fold
fold=parse(NEW+'/runs/s7_csp/smoke/5bv7.pdb')
# fold uses IMGT numbering (writer). Map: fold chain C keys == native keys?
foldH3={a[1]:a[4] for a in fold if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
natH3ca={a[1]:a[4] for a in nat if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
common=[k for k in H3 if k in foldH3 and k in natH3ca]
print('common H3 CAs:',len(common))
# framework fit (non-H3 CA on C+B) then metrics
H3s=set(H3)
fw_f=[a for a in fold if (a[0] in 'CB') and a[2]=='CA' and not (a[0]=='C' and a[1] in H3s)]
fw_n=[a for a in nat if (a[0] in 'CB') and a[2]=='CA' and not (a[0]=='C' and a[1] in H3s)]
# pair by (chain,key)
fwf={(a[0],a[1]):a[4] for a in fw_f}; fwn={(a[0],a[1]):a[4] for a in fw_n}
keys=[k for k in fwf if k in fwn]
P=np.array([fwf[k] for k in keys]); Q=np.array([fwn[k] for k in keys])
print('framework CA pairs:',len(keys))
# EP3a: in-place Fv RMSD (C+B CA)
fvf=np.array([a[4] for a in fold if a[0] in 'CB' and a[2]=='CA']); fvn=np.array([a[4] for a in nat if a[0] in 'CB' and a[2]=='CA'])
ep3a=float(np.sqrt(((fvf-fvn)**2).sum(1).mean())) if fvf.shape==fvn.shape else None
# EP3c: in-place H3 CA RMSD
P3=np.array([foldH3[k] for k in H3]); Q3=np.array([natH3ca[k] for k in H3])
ep3c=float(np.sqrt(((P3-Q3)**2).sum(1).mean()))
# EP3b: Kabsch on H3 CA then complex-wide
Pc,Qc=P3.mean(0),Q3.mean(0)
U,S,Vt=np.linalg.svd((P3-Pc).T@(Q3-Qc))
d=np.sign(np.linalg.det(U@Vt)); R=U@np.diag([1,1,d])@Vt
comf=np.array([a[4] for a in fold if a[2]=='CA']); comn=np.array([a[4] for a in nat if a[2]=='CA'])
comf_t=(R@(comf-Pc).T).T+Qc
ep3b=float(np.sqrt(((comf_t-comn)**2).sum(1).mean())) if comf.shape==comn.shape else None
print('EP3a %.3f EP3b %.3f EP3c %.3f'%(ep3a,ep3b,ep3c))
json.dump({'ep3a':ep3a,'ep3b':ep3b,'ep3c':ep3c,'n_contact':len(contact_idx)},open('/tmp/struct_partial.json','w'))
