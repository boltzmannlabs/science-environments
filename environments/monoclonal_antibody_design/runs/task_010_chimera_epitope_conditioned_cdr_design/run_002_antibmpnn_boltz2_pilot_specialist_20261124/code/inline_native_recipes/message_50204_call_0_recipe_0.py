p='code/P4_converter_build.py'
s=open(p).read()
old_start=s.index('import torch.serialization, numpy as np')
old_end=s.index('# --- sanity')
shim='''import torch.serialization, numpy as np
import numpy.core._multiarray_umath as _ma
_cands = []
for _n in ('_reconstruct',):
    _cands.append(getattr(np.core.multiarray, _n, None))
_cands += [np.ndarray, np.dtype]
for _dt in (np.dtypes.Float32DType, np.dtypes.Int64DType, np.dtypes.BoolDType):
    _cands.append(_dt)
for _g in _cands:
    if _g is None: continue
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
s=s[:old_start]+shim+s[old_end:]
open(p,'w').write(s)
print('shim v3')
