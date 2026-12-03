from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
print('tests exists', (base/'tests').exists())
if (base/'tests').exists():
 for p in (base/'tests').iterdir(): print(p)
