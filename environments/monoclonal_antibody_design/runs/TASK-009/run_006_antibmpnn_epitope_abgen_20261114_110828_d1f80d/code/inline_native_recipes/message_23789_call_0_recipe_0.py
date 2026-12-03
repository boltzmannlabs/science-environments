# Does conda base satisfy the FULL stack? torch+cuda? px_abdiff? protenix?
import sys, importlib.util as u
from pathlib import Path
T = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/epitope_abgen/model")
for p in (T/"src", T, T.parent/"Protenix", T/"scripts"):
    sys.path.insert(0, str(p))
for m in ("torch","numpy","pandas","biotite","rdkit","scipy","pyarrow","abnumber","anarcii","px_abdiff","abdata_replica_dataset","protenix"):
    print(f"{m:26s} {'OK' if u.find_spec(m) else 'MISSING'}")
try:
    import torch; print("torch", torch.__version__, "cuda", torch.cuda.is_available())
except Exception as e:
    print("torch FAIL", e)
try:
    from abnumber import Chain; print("abnumber import OK")
except Exception as e:
    print("abnumber FAIL", type(e).__name__, str(e)[:200])
try:
    import protenix; print("protenix import OK")
except Exception as e:
    print("protenix FAIL", type(e).__name__, str(e)[:200])
