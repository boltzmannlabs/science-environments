import json
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
mf=json.loads((REC/'native_returns/manifest.json').read_text())
stages=set()
for e in mf:
    p=REC/e['path']
    try: rec=json.loads(p.read_text())
    except Exception: continue
    for f in rec.get('findings',[]):
        for s in f.get('affected_stages',[]) or []: stages.add(s)
print("affected_stages referenced by leaf findings:",sorted(stages))
