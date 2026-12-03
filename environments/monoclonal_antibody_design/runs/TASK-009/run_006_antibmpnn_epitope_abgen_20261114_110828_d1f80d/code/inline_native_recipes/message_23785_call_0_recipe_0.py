# read-only dependency preflight in protenix_fresh with tool PYTHONPATH
import sys
from pathlib import Path
T = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/epitope_abgen/model")
for p in (T/"src", T, T.parent/"Protenix", T/"scripts"):
    sys.path.insert(0, str(p))
import importlib.util as u
missing = []
for m in ("torch","numpy","pandas","biotite","rdkit","scipy","pyarrow","abnumber","anarcii","px_abdiff","abdata_replica_dataset","protenix"):
    ok = bool(u.find_spec(m))
    print(f"{m:26s} {'OK' if ok else 'MISSING'}")
    if not ok: missing.append(m)
try:
    from abnumber import Chain
    print("abnumber import: OK")
except Exception as e:
    print("abnumber import FAIL:", type(e).__name__, str(e)[:120])
