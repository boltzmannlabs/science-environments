import json
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
d=json.loads((REC/'native_returns/evidence_review_result_review.json').read_text())
for f in d['findings']:
    if f['finding_id'] in ('EVREV-T005-05','EVREV-T005-06','EVREV-T005-07','EVREV-T005-08'):
        print("="*60); print(f['finding_id'],f.get('severity')); print(f['claim']); print("next:",f.get('next_action'))