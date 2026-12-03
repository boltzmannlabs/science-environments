import json, yaml, pathlib
base=pathlib.Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_003_pd1_framework_guided_cdr_design')
json.load(open(base/'sources/epitope_pd1_ligand_binding.json'))
json.load(open(base/'runs/20261110_pd1_framework_stage0_pending/provenance.json'))
print('verified files:', len(list(base.rglob('*'))))
print('workflow:', (base/'workflow.md').exists())
print('run:', (base/'runs/20261110_pd1_framework_stage0_pending/execution.md').exists())
