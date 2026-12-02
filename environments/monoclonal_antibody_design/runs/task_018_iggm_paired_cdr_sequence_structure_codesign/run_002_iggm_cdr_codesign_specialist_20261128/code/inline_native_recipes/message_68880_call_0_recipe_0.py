import sys,json,pathlib,inspect
sys.path.insert(0,'.')
import migrate_one as m
print('closure signature',inspect.signature(m.controller.closure))
print('routing signature',inspect.signature(m.controller.routing))
V3='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
cfg=json.loads(pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/controller.json').read_text())
cfg2=dict(cfg);cfg2['task_root']=V3
p=pathlib.Path('/tmp/task18_controller_v3_probe.json');p.write_text(json.dumps(cfg2))
for fn,args in [('closure',(p,)),('routing',(p,))]:
 try:
  d=getattr(m.controller,fn)(*args); print(fn,json.dumps(d)[:2500])
 except Exception as e: print(fn,'ERR',type(e).__name__,str(e)[:400])
