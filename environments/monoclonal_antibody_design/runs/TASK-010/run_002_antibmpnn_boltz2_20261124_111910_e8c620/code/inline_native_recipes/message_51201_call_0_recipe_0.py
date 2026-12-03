import sys, json
import numpy as np, torch
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
sys.path.insert(0, R+'/work/benchmark_shim'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo'); sys.path.insert(0, R+'/inputs_external/chimera-bench-repo/baselines')
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
nb=feat['numbering']['imgt']
print('imgt keys:', list(nb.keys()))
for k,v in nb.items():
    print(k, type(v), len(v) if hasattr(v,'__len__') else v)
    if isinstance(v,list):
        print(' first5:', v[:5]); print(' last5:', v[-5:])
h_mask=np.asarray(feat['cdr_masks']['imgt']['heavy'])
print('h3 idx (imgt):', np.where(h_mask==2)[0])
# heavy CA len 199 vs mask 112: mask covers ANARCI-numbered variable domain only (positions 0..111).
# What are the first/last residues of heavy_sequence vs the PDB? Print numbering for heavy
