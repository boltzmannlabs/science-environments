from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for t in ['task_003_pd1_framework_guided_cdr_design']:
 root=base/'src'/t
 for sub in ['inputs','configs','logs','workflow','sources']:
  p=root/sub
  print('\n',sub,p.exists())
  if p.exists():
   for q in p.rglob('*'):
    if q.is_file(): print(q.relative_to(root))
