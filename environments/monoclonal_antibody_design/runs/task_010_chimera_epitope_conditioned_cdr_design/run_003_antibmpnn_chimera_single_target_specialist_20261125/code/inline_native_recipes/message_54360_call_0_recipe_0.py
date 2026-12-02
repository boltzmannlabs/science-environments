from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
PY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/python"
r = terminal(f"""
{PY} - <<'PY'
import torch, numpy as np, torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([g])
    except Exception: pass
ROOT="{ROOT}"
for cid in ['2q8b_H_L_A','2r0l_H_L_A']:
    p=torch.load(f'{{ROOT}}/runs_w1_v2/predictions/{{cid}}.pt',map_location='cpu')
    print(cid,'W1 keys:',list(p.keys()))
    for k,v in p.items():
        if hasattr(v,'shape'): print('  ',k,getattr(v,'shape',None), type(v).__name__)
        elif isinstance(v,(str,list)): print('  ',k, str(v)[:120])
PY
""", timeout=60)
print(r["output"][:3000])
