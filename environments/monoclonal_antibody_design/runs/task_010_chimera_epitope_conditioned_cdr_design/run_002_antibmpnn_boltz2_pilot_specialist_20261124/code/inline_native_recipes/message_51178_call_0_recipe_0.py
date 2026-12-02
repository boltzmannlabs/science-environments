import sys, os, json
import numpy as np, torch
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
sys.path.insert(0, R+'/work/benchmark_shim'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo/baselines')
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
print('heavy keys:', [k for k in feat.keys()][:20])
h_seq=feat['heavy_sequence']; print('feat heavy len', len(h_seq))
print('cdr_masks imgt heavy len', len(feat['cdr_masks']['imgt']['heavy']))
print('heavy_ca len', len(feat['heavy_ca_coords']))
# check chothia
print('chothia heavy mask len', len(feat['cdr_masks']['chothia']['heavy']))
