import sys,json,pathlib
sys.path.insert(0,'.')
import migrate_one as m
CFG=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/controller.json')
r=m.controller.tick(CFG,read_only=False)
print('action',r.get('action'),'complete',r.get('completion',{}).get('complete'))
print('enabled now',json.loads(CFG.read_text()).get('enabled'))
print('post-tick read-only',m.controller.tick(CFG,read_only=True).get('action'))
