import sys, os, json
import numpy as np
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
sys.path.insert(0, os.path.join(R,'work/benchmark_shim'))
sys.path.insert(0, os.path.join(R,'inputs_external/chimera-bench-repo'))
sys.path.insert(0, os.path.join(R,'inputs_external/chimera-bench-repo/baselines'))
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
from chimera_utils import compute_ca_contacts, CA_CUTOFF
feat_dir=os.path.join(R,'inputs_external/chimera_data/complex_features')
import torch
for cid in ['2xwt_A_B_C','4nzt_H_L_M','2q8b_H_L_A']:
    feat=torch.load(os.path.join(feat_dir,cid+'.pt'),map_location='cpu')
    h=np.asarray(feat['heavy_ca_coords']); l=np.asarray(feat['light_ca_coords']); ag=np.asarray(feat['antigen_ca_coords'])
    ab=np.concatenate([h,l],axis=0)
    contacts=compute_ca_contacts(ab,ag,CA_CUTOFF)
    h_contacts=[c for c in contacts if c[0]<len(h)]
    print(cid, 'n_contacts', len(contacts), 'heavy contacts', len(h_contacts), 'min dist', round(float(np.linalg.norm(ab[:,None,:]-ag[None,:,:],axis=-1).min()),2))
