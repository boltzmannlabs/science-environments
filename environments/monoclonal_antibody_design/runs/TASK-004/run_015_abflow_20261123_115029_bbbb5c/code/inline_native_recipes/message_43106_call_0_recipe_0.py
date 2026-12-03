import numpy as np, collections, hashlib
R='runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
bridge=[];core=[]
for l in open(R):
    if l.startswith('ATOM'):
        k=l[22:27].strip(); xyz=[float(l[30:38]),float(l[38:46]),float(l[46:54])]
        (bridge if (l[21]=='C' and k in H3) else core).append((k,l[21],l[12:16].strip(),xyz))
b=np.array([r[3] for r in bridge]); c=np.array([r[3] for r in core])
d=np.linalg.norm(b[:,None,:]-c[None,:,:],axis=2)
cnt=collections.Counter()
for i,j in np.argwhere(d<3.0): cnt[(bridge[i][0],core[j][1],core[j][0])]+=1
print('bridge-framework pairs <3A:',int((d<3).sum()))
for k,v in sorted(cnt.items()): print(' ',k,v)
ag=[]
for l in open('runs/s1_adapter/antigen_A.pdb'):
    if l.startswith('ATOM'): ag.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
ag=np.array(ag); d2=np.linalg.norm(b[:,None,:]-ag[None,:,:],axis=2)
print('bridge-antigen min dist: %.2f A'%d2.min())
print('sha256:',hashlib.sha256(open(R,'rb').read()).hexdigest())
