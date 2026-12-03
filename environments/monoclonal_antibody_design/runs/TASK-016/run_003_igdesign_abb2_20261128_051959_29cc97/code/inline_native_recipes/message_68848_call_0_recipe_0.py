import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
from pathlib import Path
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(R)
new=json.load(open(R+'/inputs/execution_records/replacement_S4_scrmsd_package_r3.json'))
paths={str(l.output_path(a['path'])) for a in new['outputs']}
print('new paths',[Path(p).name for p in paths])
for r in l.db.execute('SELECT id,spec FROM stages'):
 collision=paths & {str(l.output_path(a['path'])) for a in json.loads(r[1])['outputs']}
 if collision:
  print('COLLIDE',r[0],'resolved=',l.resolved_stage(r[0])['id'],[Path(p).name for p in collision])
