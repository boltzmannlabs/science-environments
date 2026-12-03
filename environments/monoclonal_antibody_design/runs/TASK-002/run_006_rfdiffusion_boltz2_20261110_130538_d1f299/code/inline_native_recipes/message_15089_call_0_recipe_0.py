from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for p in base.rglob('*'):
 if p.is_file() and ('pdl1' in p.name.lower() or 'pd_l1' in p.name.lower()):
  print(p)
