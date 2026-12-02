from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/scratch/task002_prodigy_venv/bin')
print('\n'.join(x.name for x in p.iterdir() if 'prod' in x.name.lower()))
