from pathlib import Path
for base in [Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design'), Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/benchmarks')]:
 print('\n',base, base.exists())
 if base.exists():
  for p in sorted(base.rglob('*')):
   if p.is_dir() or p.suffix.lower()=='.md': print(p.relative_to(base))
