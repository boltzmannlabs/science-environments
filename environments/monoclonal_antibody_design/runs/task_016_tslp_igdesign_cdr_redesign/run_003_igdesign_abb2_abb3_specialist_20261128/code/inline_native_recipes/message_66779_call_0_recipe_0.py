import sys, json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from pathlib import Path
from ledger import Ledger
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(RUN)
plan=json.load(open(f'{RUN}/inputs/execution_records/plan.json'))
for s in plan['stages']:
    for a in s['inputs']:
        if a.get('from_stage'):
            wanted=str((Path(RUN)/a['path']).resolve())
            outs={str(l.output_path(x['path'])) for x in next(z for z in plan['stages'] if z['id']==a['from_stage'])['outputs']}
            prob='' if wanted in outs else ' <<< NOT PRODUCER OUTPUT'
            dep='' if a['from_stage'] in s['depends_on'] else ' <<< DEP NOT DECLARED'
            print(f"{s['id']:22} {a['path']:48} from={a['from_stage']}{prob}{dep}")
