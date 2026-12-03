import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
mf=json.loads((REC/'native_returns/manifest.json').read_text())
from collections import defaultdict
allarts=[]
for e in mf:
    p=REC/e['path']; rec=json.loads(p.read_text())
    arts=rec.get('artifacts',[])
    print(e['worker'],":",len(arts),"artifacts")
    for a in arts:
        ap=Path(a.get('path',''))
        exists_rec=(REC/ap).exists() if not ap.is_absolute() else ap.exists()
        exists_orig=(ORIG/ap).exists() if not ap.is_absolute() else ap.exists()
        allarts.append((str(ap), a.get('sha256','')[:16], exists_rec, exists_orig))
print("\n=== all artifact paths (rel_exists_in_recovery, exists_in_orig) ===")
for x in allarts: print(" ",x)
