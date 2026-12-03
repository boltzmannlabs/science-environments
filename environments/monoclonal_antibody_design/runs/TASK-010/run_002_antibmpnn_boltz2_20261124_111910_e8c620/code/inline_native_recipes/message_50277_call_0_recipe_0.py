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
from chimera_utils import get_cdr_indices, load_native_complex, compute_ca_contacts, CA_CUTOFF
feat_dir=os.path.join(R,'inputs_external/chimera_data/complex_features')
maps=json.load(open(os.path.join(R,'prep/mapping_tables.json')))
for cid in ['2xwt_A_B_C','4nzt_H_L_M']:
    feat=torch.load(os.path.join(feat_dir,cid+'.pt'),map_location='cpu')
    native=load_native_complex(cid,feat_dir)
    ab_ca=native['ab_ca_coords']; ag_ca=native['ag_ca_coords']
    for scheme in ('imgt','chothia'):
        idx=get_cdr_indices(feat,'H3',scheme=scheme)
        contacts=compute_ca_contacts(ab_ca,ag_ca,CA_CUTOFF)
        cdr_contacts=[c for c in contacts if c[0] in set(idx.tolist())]
        # min dist from H3 CA to antigen
        d=np.linalg.norm(ab_ca[idx][:,None,:]-ag_ca[None,:,:],axis=-1)
        print(cid,scheme,'len',len(idx),'cdr_contacts',len(cdr_contacts),'min_dist',round(float(d.min()),2))
