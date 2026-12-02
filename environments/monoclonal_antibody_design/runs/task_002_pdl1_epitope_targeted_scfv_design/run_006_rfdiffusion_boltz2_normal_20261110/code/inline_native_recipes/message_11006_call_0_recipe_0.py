from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for d in base.rglob('*'):
 if d.is_dir() and any(t in d.name.lower() for t in ['prodigy','freesasa','dockq','foldseek','benchmark']):
  print(d)
