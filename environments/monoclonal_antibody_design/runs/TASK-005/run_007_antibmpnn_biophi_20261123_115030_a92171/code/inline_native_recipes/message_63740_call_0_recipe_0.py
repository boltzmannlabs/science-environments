import json
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
rec=json.loads((REC/'research/import_preflight_reviewer.json').read_text())
f=rec['findings'][0]
print(json.dumps(f,indent=1))
print("record keys:",list(rec.keys()))