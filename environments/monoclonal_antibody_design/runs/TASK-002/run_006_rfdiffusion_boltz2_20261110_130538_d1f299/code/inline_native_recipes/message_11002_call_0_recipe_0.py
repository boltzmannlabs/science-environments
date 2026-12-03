from pathlib import Path
run=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2')
for p in sorted(run.rglob('*')):
 if p.is_dir() or p.suffix.lower()=='.md':
  print(p.relative_to(run))