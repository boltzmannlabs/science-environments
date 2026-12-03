from pathlib import Path
p=Path('/home/boltzmann10/Naga_jyothi/new_antibody properties/aggrescan3d_input.pdb')
print('exists=',p.exists())
if p.exists():
 print('size=',p.stat().st_size)
 print('mode=',oct(p.stat().st_mode & 0o777))
 with p.open(errors='replace') as f:
  lines=[next(f,'') for _ in range(8)]
 print('preview=')
 print(''.join(lines))
