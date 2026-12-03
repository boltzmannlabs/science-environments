from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261110_rf_antibody_boltz2/inputs')
for p in sorted(base.rglob('*')):
 if p.is_file(): print(p)
