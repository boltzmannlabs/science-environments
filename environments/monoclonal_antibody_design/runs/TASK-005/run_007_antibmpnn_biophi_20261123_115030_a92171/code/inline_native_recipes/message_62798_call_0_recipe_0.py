import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
mf=json.loads((REC/'native_returns/manifest.json').read_text())
for e in mf:
    p=REC/e['path']; txt=p.read_text()
    try: rec=json.loads(txt)
    except Exception: print(e['worker'],"NOT JSON (coordinator prose) - skip"); continue
    arts=rec.get('artifacts',[])
    print("\n",e['worker'],":",len(arts),"artifacts")
    for a in arts:
        ap=Path(a.get('path',''))
        ex_rec=(REC/ap).exists() if not ap.is_absolute() else ap.exists()
        ex_orig=(ORIG/ap).exists() if not ap.is_absolute() else ap.exists()
        print("  ",str(ap)[:90], a.get('sha256','')[:12], "rec",ex_rec,"orig",ex_orig)