from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/SRC_AND_RESULTS_GUIDE.md')
t=p.read_text()
for needle in ['Concrete Task Record: task_002_pdl1_epitope_targeted_scfv_design','6af33484b2d9f21f0dc8d50e','68d12a5de5b6a2fdc0e3c443','20261110_rf_antibody_boltz2']:
    print(needle, t.count(needle))
print('lines',len(t.splitlines()),'bytes',p.stat().st_size)
