p='code/P4_converter_build.py'
s=open(p).read()
old_start=s.index('import torch.serialization, numpy as np')
old_end=s.index('# --- sanity')
shim='''import torch.serialization, numpy as np
import numpy.core._multiarray_umath as _ma
for _g in (np.core.multiarray._reconstruct, np.core.multiarray.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
s=s[:old_start]+shim+s[old_end:]
open(p,'w').write(s)
print('shim v4')
