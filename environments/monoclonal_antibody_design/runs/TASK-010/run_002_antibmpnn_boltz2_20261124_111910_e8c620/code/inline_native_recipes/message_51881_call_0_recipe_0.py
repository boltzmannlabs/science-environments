# Verify pilot: designed vs native H3 region + framework integrity
seq2 = "EVQLQQSGAXELLRPGASVKLSCIVSGFKIXXXXKDTSMHWVKQRPEQGLEWIGRIDPAXXNDNSEYDPKFQXGKATITADTSSNTAYLQLSSLTSEDSAVYYCTLSXXXXXXXXHFWGQGTTLTVSSAKTTPPSVYPLAPGCSSVTLGCLVKGYFPESVTVTWNSVHTFPALLQSGLYTMSSSVTVPSSTWPSQTVTCSVAHPASSTTVDKKLE"
import torch, numpy as np, json
import torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
feat=torch.load(R+'/inputs_external/chimera_data/complex_features/2q8b_H_L_A.pt',map_location='cpu')
native=feat['heavy_sequence']
h3=np.where(np.asarray(feat['cdr_masks']['imgt']['heavy'])==2)[0]
print('native len', len(native), 'designed len', len(seq2))
# align seq2 to native full: identical lengths expected
if len(seq2)==len(native):
    diff=[i for i in range(len(native)) if seq2[i]!=native[i]]
    print('diff positions:', diff)
    print('diff inside H3 idx?', [i in set(h3.tolist()) for i in diff])
    print('native H3:', ''.join(native[i] for i in h3), 'designed H3:', ''.join(seq2[i] for i in h3))
