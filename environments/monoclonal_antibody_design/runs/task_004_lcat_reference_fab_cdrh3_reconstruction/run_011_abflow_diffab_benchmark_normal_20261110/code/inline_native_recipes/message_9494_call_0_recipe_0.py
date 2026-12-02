from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for p in sorted((base/'benchmark/monoclonal_antibody_design').rglob('*')):
 if p.is_file(): print(p.relative_to(base))
