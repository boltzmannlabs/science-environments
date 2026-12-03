import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/research')
wf = json.loads((root/'workflow_portfolio_run004.json').read_text())
g1 = wf['2_graph_G1_primary_two_arm_matched_comparison']
s = json.dumps(g1, indent=1)
i = s.find('"id": "G1.E4_protenix_refinement"')
print(s[i:i+9000])