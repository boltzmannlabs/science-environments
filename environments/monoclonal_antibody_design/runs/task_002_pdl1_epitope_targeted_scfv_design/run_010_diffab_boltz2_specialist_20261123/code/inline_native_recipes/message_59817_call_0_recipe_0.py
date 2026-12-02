import sys, json, sqlite3
from pathlib import Path
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign')
import controller as C
home=Path('/home/boltzmann10/.sci'); root=Path.cwd()
ledger=C.ledger_status(root)
NEW=['20261123_115030_1fa275','20261125_113333_4bcad2','20261125_113414_d99057']
with sqlite3.connect(f'file:{home/"state.db"}?mode=ro',uri=True) as db:
    db.row_factory=sqlite3.Row
    for label,known in [('MAIN_ONLY',['20261123_115030_1fa275']),('FRESH_SESSIONS',sorted(set(NEW+['20261123_115030_1fa275'])))]:
        target={'title':'task2_subagent','session_id':'20261123_115030_1fa275','known_session_ids':known,'alias':'task2_subagent'}
        r=C.routing(db,home,target,None)
        print('====',label,'====')
        for rid in ['sa-0-1d99ca1f','sa-0-b3011445','sa-0-b4dae9d9','sa-1-b54008b4','sa-2-164c0eab']:
            print(' ',rid,'delivered' if rid in r['delivered_run_ids'] else 'NOT-delivered')
        print(' missing_return_roles:',r['missing_return_roles'])
        print(' issues:',r['issues'])
