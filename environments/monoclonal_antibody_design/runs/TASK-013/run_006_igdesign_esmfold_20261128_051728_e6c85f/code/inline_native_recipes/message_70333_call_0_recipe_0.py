import sys, json
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/discoveryrsi_resume_20261125T050234Z')
import migrate_one as m
print("controller file:", m.controller.__file__)
cp='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/repair_20261128T134526Z/task13/controller.before.json'
cfg=json.load(open(cp))
led=m.ledger_status(cfg)
route=m.controller.routing(cfg,ledger=led) if 'ledger' in m.controller.routing.__code__.co_varnames else m.controller.routing(cfg)
print("routing delivered:", route.get('delivered_run_ids'))
print("routing missing:", route.get('missing_return_roles'))
cl=m.controller.closure(led,route)
print("CLOSURE:", json.dumps(cl,indent=1)[:3000])
