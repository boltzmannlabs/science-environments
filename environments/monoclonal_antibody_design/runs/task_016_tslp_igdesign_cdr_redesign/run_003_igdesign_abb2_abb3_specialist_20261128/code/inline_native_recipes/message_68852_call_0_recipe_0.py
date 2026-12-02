import json,hashlib
from sci_tools import write_file,terminal
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import sqlite3
c=sqlite3.connect(f'{RUN}/.execution/ledger.sqlite3')
d=json.loads(c.execute("select spec from stages where id='S4_scrmsd_package_r2'").fetchone()[0])
d['id']='S4_scrmsd_package_r4'
d['outputs']=[{'path':o['path']} for o in d['outputs']]  # keep versioned r2 paths -> but collide with r2? blocked r2 resolves r2, exempt?
# change to r4 to be safe
d['outputs']=[{'path':o['path'].replace('_r2','_r4')} for o in d['outputs']]
d['parameters']['driver_revision']='include canonical deliverables as validated evidence artifacts'
f=f'{RUN}/inputs/execution_records/replacement_{d["id"]}.json'
write_file(f,json.dumps(d,indent=2))
r=terminal(f'python3 {LED} --root {RUN} replace-stage --stage S4_scrmsd_package_r2 --file {f} --reason "Include canonical deliverable filenames as extra verified evidence artifacts from the same validated science."')
print(r.get('exit_code'),r.get('output'))
