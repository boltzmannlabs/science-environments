import json
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
wf = json.loads((root/'research/workflow_portfolio_run004.json').read_text())
bp = json.loads((root/'research/benchmark_protocol_run004.json').read_text())
# list the benchmark protocol's endpoint list (C1-C10 and E01-E14 refs)
for k in bp:
    if k.startswith(('2_','3_','4_')):
        v = bp[k]
        s = json.dumps(v)
        print('==', k, '==')
        print(s[:2600], '\n')