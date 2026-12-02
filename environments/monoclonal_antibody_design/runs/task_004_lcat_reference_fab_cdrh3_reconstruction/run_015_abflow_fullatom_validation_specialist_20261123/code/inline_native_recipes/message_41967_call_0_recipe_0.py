import numpy as np
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
def xyz(path,chains):
    out=[]
    for l in open(path):
        if l.startswith('ATOM') and l[21] in chains:
            out.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return np.array(out)
br=xyz(R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb',{'C'})
# bridge residues only
bridge=[]
for l in open(R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k in ['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']:
            bridge.append([float(l[30:38]),float(l[38:46]),float(l[46:54])])
bridge=np.array(bridge)
ag=xyz(R+'/runs/s1_adapter/antigen_A.pdb',{'A'})
d=np.linalg.norm(bridge[:,None,:]-ag[None,:,:],axis=2)
print('bridge-antigen min dist: %.2f A'%d.min())
print('bridge-antigen pairs <4A:',int((d<4).sum()),' <3A:',int((d<3).sum()))
# also bridge vs antibody core (excluding bridge itself)
core=xyz(R+'/runs/s1_adapter/antibody_HL_masked.pdb',{'C','B'})
d2=np.linalg.norm(bridge[:,None,:]-core[None,:,:],axis=2)
print('bridge-antibody(min over non-bridge) min dist: %.2f A'%d2.min())
print('bridge-framework pairs <3A:',int((d2<3).sum()))
