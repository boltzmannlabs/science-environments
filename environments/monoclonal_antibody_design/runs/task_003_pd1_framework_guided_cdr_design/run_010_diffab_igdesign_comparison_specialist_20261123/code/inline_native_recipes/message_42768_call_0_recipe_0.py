import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/research')
wf = json.loads((root/'workflow_portfolio_run004.json').read_text())
g1 = wf['2_graph_G1_primary_two_arm_matched_comparison']
print('G1 keys:', list(g1.keys()))
print(json.dumps(g1, indent=1)[:14000])