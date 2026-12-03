import sys,json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
l=Ledger(R)
for sid in ['S4_scrmsd_package_r1','S5_wfb_diagnostic_r1']:
 row=l.db.execute('select spec from stages where id=?',(sid,)).fetchone()
 s=json.loads(row[0]); print('===',sid)
 for a in s['inputs']: print('  ',a['path'].split('/')[-1],a.get('from_stage'))
 try: l.check_inputs(s);print(' OK')
 except Exception as e: print(' FAIL',str(e)[:150])
