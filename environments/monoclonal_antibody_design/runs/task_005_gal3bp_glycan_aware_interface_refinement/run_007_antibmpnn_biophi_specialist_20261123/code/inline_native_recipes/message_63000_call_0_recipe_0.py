import json
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
RUN=REC/'run_001_antibmpnn_interface_refinement'
labels=json.loads((RUN/'results/comparability_labels.json').read_text())
print(type(labels),list(labels.keys())[:5])
for k,v in labels.items(): print(k,'->',type(v),str(v)[:120])