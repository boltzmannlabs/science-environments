p='code/P4_converter_build.py'
s=open(p).read()
old_start=s.index('import torch.serialization, numpy as np')
old_end=s.index('# --- sanity')
shim='''import torch.serialization, numpy as np
import numpy.core._multiarray_umath as _ma
for _g in (np.core.multiarray._reconstruct, np.ndarray, np.dtype):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
s=s[:old_start]+shim+s[old_end:]
open(p,'w').write(s)
print('shim v2')
