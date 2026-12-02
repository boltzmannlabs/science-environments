from pathlib import Path
root=Path('/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/AbFlow')
for sub in ['all_data','data','evaluation','checkpoints','summaries']:
 p=root/sub
 print('\n',sub,'exists',p.exists())
 if p.exists():
  files=[x for x in p.rglob('*') if x.is_file()]
  print('files',len(files))
  for x in files[:80]: print(' ',x.relative_to(root))
