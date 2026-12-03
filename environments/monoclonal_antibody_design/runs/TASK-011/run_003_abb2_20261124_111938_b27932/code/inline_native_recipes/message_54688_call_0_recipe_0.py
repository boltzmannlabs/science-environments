import json, sqlite3, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# Compute directory identity the way runtime's identity() likely does
import sys; sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import identity, canonical
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files={f:sha(R+'/results/structures_v2/'+f) for f in sorted(__import__('os').listdir(R+'/results/structures_v2'))}
for payload in [files, sorted(files.items()), {'files':files}]:
    print(identity(payload))
