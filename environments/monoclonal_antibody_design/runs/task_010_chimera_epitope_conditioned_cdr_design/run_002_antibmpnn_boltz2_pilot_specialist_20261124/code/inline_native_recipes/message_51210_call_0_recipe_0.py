import sys, json
import numpy as np, torch
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
sys.path.insert(0, R+'/work/benchmark_shim'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo/baselines')
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
nb=feat['numbering']['imgt']['heavy']
print('first10 numbering:', nb[:10])
print('H3 positions (96-100...):', [ (i,nb[i]) for i in range(90,105) if i < len(nb)])
h_mask=np.asarray(feat['cdr_masks']['imgt']['heavy'])
h3=np.where(h_mask==2)[0]
print('H3 entries:', [(i, nb[i]) for i in h3])
print('H3 seq:', ''.join(nb[i][2] for i in h3))
print('heavy_sequence[0:15]:', feat['heavy_sequence'][:15], '...len', len(feat['heavy_sequence']))
print('nb seq:', ''.join(e[2] for e in nb))
