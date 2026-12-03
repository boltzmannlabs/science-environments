from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for p in [base/'benchmark', base/'results/task_002_pdl1_epitope_targeted_scfv_design', base/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2']:
 print('\n',p)
 for x in sorted(p.iterdir()):
  print(('DIR ' if x.is_dir() else 'FILE'), x.name)
