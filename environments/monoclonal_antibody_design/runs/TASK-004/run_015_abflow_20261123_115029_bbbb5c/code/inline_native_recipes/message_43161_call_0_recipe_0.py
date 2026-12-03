import numpy as np, collections, hashlib
R='runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
bridge=[];fw=[]
for l in open(R):
    if l.startswith('ATOM'):
        k=l[22:27].strip(); xyz=[float(l[30:38]),float(l[38:46]),float(l[46:54])]
        if l[21]=='C' and k in H3: bridge.append((k,l[12:16].strip(),xyz))
        elif not (l[21]=='C' and k in ('104','118')): fw.append(xyz)
b=np.array([r[2] for r in bridge]); f=np.array(fw)
d=np.linalg.norm(b[:,None,:]-f[None,:,:],axis=2)
print('bridge heavy-atom vs framework(<2.2A, excl 104/118):',int((d<2.2).sum()))
print('bridge heavy-atom vs framework(<3.0A):',int((d<3.0).sum()))
ag=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in open('runs/s1_adapter/antigen_A.pdb') if l.startswith('ATOM')])
d2=np.linalg.norm(b[:,None,:]-ag[None,:,:],axis=2)
print('bridge-antigen min dist: %.2f A'%d2.min())
print('sha256:',hashlib.sha256(open(R,'rb').read()).hexdigest())
