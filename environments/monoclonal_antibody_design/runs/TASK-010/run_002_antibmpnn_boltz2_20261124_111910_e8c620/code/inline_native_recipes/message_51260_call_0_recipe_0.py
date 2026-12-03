p='code/W1_S2_convert.py'
s=open(p).read()
anchor='import numpy as np\nimport torch\n'
shim='''import numpy as np
import torch
import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
s=s.replace(anchor, shim, 1)
# remove the duplicated later shim if present
s=s.replace('''maps = json.load(open(os.path.join(ROOT, "prep/mapping_tables.json")))
import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
''','maps = json.load(open(os.path.join(ROOT, "prep/mapping_tables.json")))\n')
open(p,'w').write(s)
print('shim moved to top')
