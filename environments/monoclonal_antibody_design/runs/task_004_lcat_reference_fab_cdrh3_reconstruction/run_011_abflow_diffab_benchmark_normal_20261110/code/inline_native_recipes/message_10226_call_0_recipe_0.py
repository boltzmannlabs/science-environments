from pathlib import Path
p=Path('/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/AbFlow/checkpoints')
for x in sorted(p.iterdir()):print(x.name,x.stat().st_size)
