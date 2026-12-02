# Decode: struct_only CSP regenerates STRUCTURE not sequence (S passthrough: bridge GLYs stay GLY).
# Framework disp 92A mean 18.6 = internal-frame writer artifact (known from WF4: antibody written in model frame,
# antigen native frame; rigid transform). Check: is gen-antibody a RIGID transform of ori-antibody?
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
import numpy as np
def parse(path):
    atoms=[]
    for l in open(path):
        if l.startswith('ATOM'):
            atoms.append((l[21],l[22:27].strip(),l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return atoms
gen=parse(NEW+'/runs/s7_csp/smoke/5bv7.pdb'); ori=parse(NEW+'/runs/s7_csp/smoke/5bv7_original.pdb')
H3set={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
# Kabsch-fit gen framework onto ori framework
P=np.array([a[3] for a in ori if a[0]=='C' and a[1] not in H3set][:1500])
Q=np.array([a[3] for a in gen if a[0]=='C' and a[1] not in H3set][:1500])
Pc,Qc=P.mean(0),Q.mean(0)
U,S,Vt=np.linalg.svd((Q-Qc).T@(P-Pc))
d=np.sign(np.linalg.det(U@Vt))
R=U@np.diag([1,1,d])@Vt
Qr=(R@(Q-Qc).T).T+Pc
rmsd=np.sqrt(((Qr-P)**2).sum(1).mean())
print('post-Kabsch framework RMSD (first 1500 atoms): %.3f A'%rmsd)
# per-residue H3 CA RMSD after that fit
cas_o={(a[1]):a[3] for a in ori if a[0]=='C' and a[1] in H3set}
cas_g={(a[1]):a[3] for a in gen if a[0]=='C' and a[1] in H3set}
import math
H3l=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
# apply same transform to gen H3 CAs
G=np.array([cas_g[k] for k in H3l]); Gr=(R@(G-Qc).T).T+Pc
O=np.array([cas_o[k] for k in H3l])
h3rmsd=np.sqrt(((Gr-O)**2).sum(1).mean())
print('H3 CA RMSD vs bridge (framework-fitted): %.2f A'%h3rmsd)
# geometry: CA-CA after writer
d=[np.linalg.norm(Gr[i+1]-Gr[i]) for i in range(len(Gr)-1)]
print('H3 CA-CA after fit: min %.2f max %.2f'%(min(d),max(d)))
