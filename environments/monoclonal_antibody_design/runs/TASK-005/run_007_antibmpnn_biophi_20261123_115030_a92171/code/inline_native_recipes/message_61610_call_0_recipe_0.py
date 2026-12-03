import json
from pathlib import Path
p=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task5_subagent/recovery.json")
print("exists:",p.exists())
if p.exists():
    print(json.dumps(json.loads(p.read_text()),indent=2)[:20000])