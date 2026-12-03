import json
from pathlib import Path
seqs = json.loads(Path('/home/boltzmann10/.sci/workspace/outputs/platform_seqs.json').read_text())
order = ['reference'] + [f'b_hcdr123_{i:02d}' for i in range(1,6)] + [f'b_hcdr3_{i:02d}' for i in range(1,6)]
assert set(order) == set(seqs.keys()) and len(seqs) == 11
for k in order:
    vh, vl = seqs[k]
    print(k, len(vh), len(vl))
Path('/home/boltzmann10/.sci/workspace/outputs/platform_job_order.json').write_text(json.dumps(order))
print('ok')
