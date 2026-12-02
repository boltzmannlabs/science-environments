import json
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
d = json.loads((ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json").read_text())
# R004-007 and metadata
for f in d['findings']:
    if f['finding_id'].endswith('R004-007'):
        print("R004-007:", json.dumps(f, indent=1))
print("\nreview_started_after_epoch:", d.get('review_started_after_epoch'))
print("last_validated_stage:", d.get('last_validated_stage'))
print("frozen_digests:", json.dumps(d.get('frozen_digests'), indent=1))
print("verdict_rationale:", d.get('verdict_rationale'))
print("scientific_execution_performed:", d.get('scientific_execution_performed'))
print("num findings:", len(d['findings']))