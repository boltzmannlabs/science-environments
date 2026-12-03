from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r=terminal(f"""
echo '=== design_receipt keys/score ==='
/home/boltzmann10/anaconda3/bin/python -c "
import json
d=json.load(open('{ROOT}/runs_w1_v2/design_receipt.json'))
print('keys:',list(d.keys()))
print(str(d)[:1200])"
echo '=== diffab manifest sample ==='
head -c 1200 {ROOT}/runs_w1_v2/diffab_design_manifest.json
echo; echo '=== W1 predictions design_score stats ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import glob,torch,numpy as np,torch.serialization,numpy.core.multiarray as _mm
for g in (_mm._reconstruct,_mm.scalar,np.ndarray,np.dtype,np.dtypes.Float32DType,np.dtypes.Float64DType,np.dtypes.Int64DType,np.dtypes.Int32DType,np.dtypes.BoolDType,np.dtypes.UInt8DType):
    try:torch.serialization.add_safe_globals([g])
    except:pass
v=[]
for p in sorted(glob.glob('{ROOT}/runs_w1_v2/predictions/*.pt')):
    d=torch.load(p,map_location='cpu'); v.append((p.split('/')[-1],d.get('design_score')))
print('n:',len(v),'non-null scores:',sum(1 for _,x in v if x is not None))
print('sample:',v[:5])
PY
""", timeout=60)
print(r["output"][:4000])
