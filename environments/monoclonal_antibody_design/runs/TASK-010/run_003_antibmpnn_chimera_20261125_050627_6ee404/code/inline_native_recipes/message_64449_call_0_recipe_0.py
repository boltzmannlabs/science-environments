from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
PY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/python"
r=terminal(f"""
{PY} - <<'PY'
import torch,numpy as np,torch.serialization,numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try:torch.serialization.add_safe_globals([g])
    except:pass
p='{ROOT}/inputs_external/chimera_data/complex_features/4g6j_H_L_A.pt'
d=torch.load(p,map_location='cpu')
print('keys:',list(d.keys()))
h=d['heavy_sequence'];print('heavy len',len(h),'seq',h)
m=d['cdr_masks']
for scheme in m:
    arr=np.asarray(m[scheme]['heavy'])
    idx=np.where(arr==2)[0]
    print(scheme,'H3 idx',idx.tolist(),'residues',''.join(h[i] for i in idx))
# check residue numbering if present
for k in d:
    if 'res' in k.lower() or 'num' in k.lower():
        print(k, str(d[k])[:200])
PY
""", timeout=60)
print(r["output"][:3000])
