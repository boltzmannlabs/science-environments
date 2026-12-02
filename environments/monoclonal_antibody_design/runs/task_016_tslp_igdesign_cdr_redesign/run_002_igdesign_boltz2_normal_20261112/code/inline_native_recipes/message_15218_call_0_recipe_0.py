import json
from pathlib import Path
r = json.loads(Path('/home/boltzmann10/.sci/plugin-data/agent-plugin-boltzmann-07d90381/upload-receipts-v1/afbec82d81cc470cb61fd1d942f850a1.json').read_text())
def walk(d, pre=''):
    for k, v in d.items():
        if isinstance(v, dict): walk(v, pre+k+'.')
        elif isinstance(v, str) and len(v) > 80: print(f"{pre+k}: <{len(v)} chars>")
        else: print(f"{pre+k}: {v}")
walk(r)
