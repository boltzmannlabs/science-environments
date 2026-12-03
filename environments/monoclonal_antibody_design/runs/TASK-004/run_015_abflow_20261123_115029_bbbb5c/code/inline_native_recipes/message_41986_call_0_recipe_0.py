# Inspect the local geometry around the anchors to choose a clean exit direction
import numpy as np
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
recs=[]
for l in open(R+'/runs/s1_adapter/antibody_HL_masked.pdb'):
    if l.startswith('ATOM'):
        recs.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
def ca_of(chain,key):
    for r in recs:
        if r[0]==chain and r[1]==key and r[2]=='CA': return r[4]
A=ca_of('C','104'); B=ca_of('C','118')
# neighbors that clash: C23,C24,C3..C6, C118,C119
print('C104 CA',A,'C118 CA',B)
for k in ['3','4','5','6','23','24','118','119']:
    p=ca_of('C',k); print(f'  C{k} CA',p,' dist to C104: %.2f'%np.linalg.norm(p-A),' to C118: %.2f'%np.linalg.norm(p-B))
# ligth chain proximity
for k in ['104','105','106']:
    p=ca_of('B',k) if any(r[0]=='B' and r[1]==k for r in recs) else None
    if p is not None: print(f'  B{k} CA',p)
# antibody centroid and antigen centroid
ab=np.array([r[4] for r in recs]); ag=[]
for l in open(R+'/runs/s1_adapter/antigen_A.pdb'):
    if l.startswith('ATOM'): ag.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
ag=np.array(ag)
print('ab centroid',ab.mean(0),' ag centroid',ag.mean(0))
mid=(A+B)/2
w=mid-ab.mean(0); u=(B-A)/np.linalg.norm(B-A); w=w-u*np.dot(w,u); w/=np.linalg.norm(w)
print('mid',mid,' w (away from core)',w)
t_ag=ag.mean(0)-mid; t_ag/=np.linalg.norm(t_ag)
print('t_ag',t_ag,' dot(w,t_ag)=%.3f'%np.dot(w,t_ag))
