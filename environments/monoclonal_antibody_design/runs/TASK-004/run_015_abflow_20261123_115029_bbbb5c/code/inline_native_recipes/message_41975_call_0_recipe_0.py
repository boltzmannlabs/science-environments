import numpy as np
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
# find which framework atoms are within 3 A of the bridge
bridge=[]; core=[]
for l in open(R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'):
    if l.startswith('ATOM'):
        rec=(l[21],l[22:27].strip(),l[12:16].strip(),float(l[30:38]),float(l[38:46]),float(l[46:54]))
        if l[21]=='C' and rec[1] in ['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']:
            bridge.append(rec)
        else:
            core.append(rec)
b=np.array([[r[3],r[4],r[5]] for r in bridge]); c=np.array([[r[3],r[4],r[5]] for r in core])
d=np.linalg.norm(b[:,None,:]-c[None,:,:],axis=2)
hits=np.argwhere(d<3.0)
# map to residues
import collections
cnt=collections.Counter()
for i,j in hits:
    cnt[(bridge[i][1],core[j][0],core[j][1])]+=1
for k,v in sorted(cnt.items())[:25]: print(k,v)
print('distinct bridge residues clashing:',len({k[0] for k in cnt}))
