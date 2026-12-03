from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results')
for task in ['task_001_her2_trastuzumab_interaction_optimization','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement','task_006_egfr_scfv_design']:
 print('\n##',task)
 for run in (base/task).iterdir():
  if run.is_dir():
   print('run',run.name)
   for d in run.rglob('*'):
    if d.is_dir() and ('benchmark' in d.name.lower() or 'tool' in d.name.lower()):
     print(' ',d.relative_to(run))
