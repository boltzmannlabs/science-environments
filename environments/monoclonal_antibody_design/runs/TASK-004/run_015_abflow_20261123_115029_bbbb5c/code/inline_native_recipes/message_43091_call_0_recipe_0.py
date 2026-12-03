import numpy as np, collections, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
def load(path, split_bridge=False):
    bridge=[];core=[]
    for l in open(path):
        if l.startswith('ATOM'):
            k=l[22:27].strip(); xyz=[float(l[30:38]),float(l[38:46]),float(l[46:54])]
            rec=(k,l[21],l[12:16].strip(),xyz)
            if split_bridge and l[21]=='C' and k in H3: bridge.append(rec)
            else: core.append(rec)
    return bridge,core
br_path=R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'
bridge,core=load(br_path,split_bridge=True)
b=np.array([r[3] for r in bridge]); c=np.array([r[3] for r in core])
d=np.linalg.norm(b[:,None,:]-c[None,:,:],axis=2)
cnt=collections.Counter()
for i,j in np.argwhere(d<3.0): cnt[(bridge[i][0],core[j][1],core[j][0])]+=1
print('bridge-framework pairs <3A:',int((d<3).sum()))
for k,v in sorted(cnt.items()): print(' ',k,v)
ag=[]
for l in open(R+'/runs/s1_adapter/antigen_A.pdb'):
    if l.startswith('ATOM'): ag.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
ag=np.array(ag); d2=np.linalg.norm(b[:,None,:]-ag[None,:,:],axis=2)
print('bridge-antigen min dist: %.2f A'%d2.min())
print('bridge sha256:',hashlib.sha256(open(br_path,'rb').read()).hexdigest())
# sequence check: all GLY
print('all GLY:',{r[0] for r in bridge} and all(l[17:20].strip()=='GLY' for l in open(br_path) if l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3))
# chain completeness
chains=sorted({l[21] for l in open(br_path) if l.startswith('ATOM')})
print('chains:',chains)
