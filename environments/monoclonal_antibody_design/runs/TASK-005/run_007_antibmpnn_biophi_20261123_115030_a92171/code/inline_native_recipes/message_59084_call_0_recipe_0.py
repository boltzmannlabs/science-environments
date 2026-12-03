import json
from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/completion_push_20261125T112101Z/task5_subagent/recovery.json")
print("exists:", p.exists())
if p.exists():
    d = json.loads(p.read_text())
    print(json.dumps(d, indent=2)[:20000])