import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(R)
for row in l.db.execute("SELECT id,spec,state FROM stages WHERE superseded_by IS NULL ORDER BY id"):
    spec=json.loads(row[1])
    try: l.check_inputs(spec); print(row[0],row[2],'OK')
    except Exception as e: print(row[0],row[2],'FAIL',str(e)[:120])
