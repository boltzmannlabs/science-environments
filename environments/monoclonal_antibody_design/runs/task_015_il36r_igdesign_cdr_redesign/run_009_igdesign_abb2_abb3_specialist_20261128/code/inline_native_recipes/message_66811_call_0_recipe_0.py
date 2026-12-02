import sys, json, traceback
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
plan=json.load(open(ROOT+'/research/plan.json'))
l=ledger.Ledger(ROOT)
try:
    print(l.import_plan(plan))
except Exception:
    traceback.print_exc()
