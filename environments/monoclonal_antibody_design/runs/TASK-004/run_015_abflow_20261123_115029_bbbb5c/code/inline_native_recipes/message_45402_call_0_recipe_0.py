# min atom dist 0.31 A: the cached X IS (near-)identical to native H3 coordinates (likely exact, ordering/atom naming differences).
# Precisely characterize: per-residue CA comparison cached vs native
import pickle, numpy as np
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
X=np.asarray(pep['5bv7']['X'])
native='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
ORDER=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
nat_ca=[]
natN={}
for l in open(native):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k in ORDER:
            natN.setdefault(k,{})[l[12:16].strip()]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
# X[i][1] should be CA (index 1 in 14-atom layout N,CA,C,CB,...)
for i,k in enumerate(ORDER):
    ca_c=X[i][1]
    ca_n=natN[k].get('CA')
    if ca_n is not None:
        print(k,'cached-CA',np.round(ca_c,2),'native-CA',np.round(ca_n,2),'d=%.2f'%np.linalg.norm(ca_c-ca_n))
    else:
        print(k,'no native CA')
