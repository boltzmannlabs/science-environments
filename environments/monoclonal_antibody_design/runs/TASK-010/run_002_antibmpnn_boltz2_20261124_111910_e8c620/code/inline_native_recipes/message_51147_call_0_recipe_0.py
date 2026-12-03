# add the safe-globals shim to W1_S2_convert.py (same as P4)
p='code/W1_S2_convert.py'
s=open(p).read()
shim='''import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
anchor='maps = json.load(open(os.path.join(ROOT, "prep/mapping_tables.json")))'
s=s.replace(anchor, shim+anchor, 1)
# fix torch.save for dict with numpy floats - fine. rerun
open(p,'w').write(s)
print('shimmed')
