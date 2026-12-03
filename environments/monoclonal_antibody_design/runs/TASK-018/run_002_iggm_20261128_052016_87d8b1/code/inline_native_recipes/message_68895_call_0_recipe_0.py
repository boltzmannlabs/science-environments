import json, pathlib, shutil
CFG=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/controller.json')
V3='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
bak=CFG.with_name('controller.before-v3-pin.json')
if not bak.exists(): shutil.copy2(CFG,bak)
cfg=json.loads(CFG.read_text()); cfg['task_root']=V3
CFG.write_text(json.dumps(cfg,indent=2)+'\n')
print('backed up',bak,'-> task_root',cfg['task_root'])
