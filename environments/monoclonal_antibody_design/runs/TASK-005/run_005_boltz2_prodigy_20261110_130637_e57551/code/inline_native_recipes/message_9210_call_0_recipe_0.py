from pathlib import Path
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design')
print('exists',p.exists())
if p.exists():
    print([str(x) for x in p.iterdir()])
