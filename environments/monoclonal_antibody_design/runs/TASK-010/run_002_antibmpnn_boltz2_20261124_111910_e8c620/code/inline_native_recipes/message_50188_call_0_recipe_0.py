# Patch the pinned repo copy? NO — must retain source unmodified per WF-001. Instead create a sitecustomize-style shim:
# our driver adds torch.serialization.add_safe_globals before importing chimera_utils.
p='code/P4_converter_build.py'
s=open(p).read()
shim='''import torch.serialization, numpy as np
try:
    torch.serialization.add_safe_globals([np.core.multiarray._reconstruct])
except Exception:
    pass
import numpy.core._multiarray_umath as _ma
for _g in (np.ndarray, np.dtype, np._globals._NoValue):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
'''
s=s.replace('sys.path.insert(0, os.path.join(REPO, "baselines"))\n\n# --- sanity', 'sys.path.insert(0, os.path.join(REPO, "baselines"))\n'+shim+'\n# --- sanity')
open(p,'w').write(s)
print('shim added')
