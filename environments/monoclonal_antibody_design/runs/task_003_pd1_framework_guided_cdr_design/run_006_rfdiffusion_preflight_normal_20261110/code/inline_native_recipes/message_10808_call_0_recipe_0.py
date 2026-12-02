from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set')
for x in sorted(p.iterdir()): print(x.name)
