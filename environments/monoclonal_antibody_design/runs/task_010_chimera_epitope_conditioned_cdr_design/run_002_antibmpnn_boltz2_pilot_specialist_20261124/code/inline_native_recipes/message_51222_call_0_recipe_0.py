# How does heavy_ca_coords (199) relate to numbering (112)? Probably full chain incl. Fc; first 112 = variable domain.
import sys
import numpy as np, torch
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
sys.path.insert(0, R+'/work/benchmark_shim')
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
h_seq=feat['heavy_sequence']; nb=feat['numbering']['imgt']['heavy']
nbseq=''.join(e[2] for e in nb)
print('full seq startswith nbseq:', h_seq.startswith(nbseq))
print('h_seq[0:112]==nbseq:', h_seq[:112]==nbseq)
# so heavy_ca[0:112] maps to numbering. Verify with ab concat in harness: ab_ca = concat(h_ca,l_ca); get_cdr_indices uses h_mask (112) directly on that array -> H3 idx 96..100 valid only if variable domain is at start.
print('OK: mask applies to first 112 CA of heavy chain')
