import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(R)
for row in l.db.execute("SELECT id,spec FROM stages WHERE superseded_by IS NULL ORDER BY id"):
    spec=json.loads(row[1])
    if spec['state'] if 'state' in spec else False: pass
    try:
        l.check_inputs(spec)
        print(row[0],'OK')
    except Exception as e:
        print(row[0],'FAIL',str(e)[:100])
