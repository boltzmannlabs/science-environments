import json
from pathlib import Path
seqs = json.loads(Path('/home/boltzmann10/.sci/workspace/outputs/platform_seqs.json').read_text())
for k in ['b_hcdr123_01','b_hcdr123_02','b_hcdr123_03','b_hcdr123_04','b_hcdr123_05']:
    print(k, seqs[k][0])
print()
for k in ['b_hcdr3_01','b_hcdr3_02','b_hcdr3_03','b_hcdr3_04','b_hcdr3_05']:
    print(k, seqs[k][0])
