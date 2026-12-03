# Compare cached S vs native H3 (AREGAAVRSFYYSYYGMDV) - it differs! RDKVRWEEFNKKSGIDYAD vs native.
# Also compare cached X vs native H3 coordinates.
import pickle, numpy as np, sys, os
sys.path.insert(0,'/home/boltzmann10/lcat_task004/AbFlow')
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
X=np.asarray(pep['5bv7']['X'])  # (19,14,3)
native='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
ORDER=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
nat={}
for l in open(native):
    if l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3:
        k=l[22:27].strip()
        nat.setdefault(k,{})[l[12:16].strip()]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
# compare first atoms (X[0][:3] should be N,CA,C of first residue)
print('cached X[0] first 3 atoms:')
print(X[0][:3])
print('native 105 N,CA,C:')
print(nat['105'].get('N'),nat['105'].get('CA'),nat['105'].get('C'))
# centroid comparison
print('cached X centroid:',X.reshape(-1,3).mean(0))
allc=np.concatenate([np.array(list(v.values())) for v in nat.values()])
print('native H3 centroid:',allc.mean(0))
d=np.linalg.norm(X.reshape(-1,3).mean(0)-allc.mean(0))
print('centroid distance: %.2f A'%d)
# min atom-atom distance between cached X and native H3 atoms
from scipy.spatial import cKDTree
t=cKDTree(allc)
dist,_=t.query(X.reshape(-1,3))
print('min cached-X to native-H3 atom dist: %.2f A; mean %.2f'%(dist.min(),dist.mean()))
