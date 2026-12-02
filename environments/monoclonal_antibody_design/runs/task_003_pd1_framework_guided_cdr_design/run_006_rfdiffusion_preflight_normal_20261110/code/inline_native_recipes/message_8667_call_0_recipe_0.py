from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
guide=(base/'SRC_AND_RESULTS_GUIDE.md').read_text()
required=[
'src/task_003_pd1_framework_guided_cdr_design/',
'20261110_pd1_framework_stage0_pending',
'rfdiffusion_proteinmpnn',
'epitope_abgen',
'No Boltzmann design job was submitted'
]
print({x:(x in guide) for x in required})
task=base/'src/task_003_pd1_framework_guided_cdr_design'
paths=['README.md','approaches.md','workflow.md','sources/provenance.md','inputs/framework.pdb','inputs/pd1_target.pdb','workflow/execution_status.md','runs/20261110_pd1_framework_stage0_pending/execution.md','runs/20261110_pd1_framework_stage0_pending/provenance.json','runs/20261110_pd1_framework_stage0_pending/configs/workflow_config.yaml']
print('missing:', [p for p in paths if not (task/p).exists()])
print('guide_lines:', len(guide.splitlines()))