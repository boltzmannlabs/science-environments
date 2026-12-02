from sci_tools import terminal
code=r'''
import sys, json, sqlite3
from pathlib import Path
ARCH=Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture')
sys.path.insert(0,str(ARCH/'native_campaign'))
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor')
sys.path.insert(0,str(ARCH/'execution_runtime'))
import controller, native_helpers as native
home=Path('/home/boltzmann10/.sci')
cc=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task8_subagent/controller.json'))
target=cc['target']
db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True)
routes=controller.routing(db,str(home),target)
ledger=controller.ledger_status(Path(target['output_directory']))
cl=controller.closure(ledger,routes)
print(json.dumps({'closure':cl,'missing_return_roles':routes['missing_return_roles'],'delivered':routes['delivered_run_ids'],'fully_returned_review_ids':routes['fully_returned_review_ids'],'issues':routes['issues'],'active':routes['active'],'ledger_complete':ledger['completion']['complete'],'ledger_reasons':ledger['completion']['reasons'],'stage_updates':[(s['id'],s['state'],s['updated']) for s in ledger.get('stages',[])],'reviews':ledger.get('reviews',[]),'edges':routes['edges']},indent=1))
'''
open('/tmp/closure_probe.py','w').write(code)
o=terminal('/home/boltzmann10/anaconda3/bin/python /tmp/closure_probe.py')
print(o['output'][:7000])
