import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
pr = json.loads((root/'research/phase_review_run004.json').read_text())
for f in pr['findings']:
    print(f.get('finding_id'), '|', f.get('severity'), '|', f.get('owner'), '|', f.get('affected_stages'), '|', (f.get('claim') or '')[:130])