import json
from pathlib import Path
d=Path('execution/execution_closure_v2/.execution/attempts')
for a in d.iterdir():
    print('=== attempt',a.name)
    for f in ['process.json','finished.json','launcher.log','output.log']:
        p=a/f
        if p.exists(): print(f,':',p.read_text()[:300])
