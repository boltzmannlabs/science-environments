import json, hashlib, re
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
# find the candidate/reference sequences used in prior run - designed_sequences.fasta
fasta=ORIG/"results/designed_sequences.fasta"
print("fasta exists:",fasta.exists(), fasta.stat().st_size if fasta.exists() else 0)
txt=fasta.read_text()
headers=re.findall(r'^>(.+)$',txt,re.M)
print("headers:",headers[:15],"... total",len(headers))
# Print first records
recs=re.split(r'^>',txt,flags=re.M)[1:]
for r in recs[:3]:
    lines=r.splitlines(); print(">",lines[0],"len",len("".join(lines[1:])))
# controls.json
ctl=ORIG/"inputs/controls.json"
print("\ncontrols:",json.dumps(json.loads(ctl.read_text()),indent=1)[:1500] if ctl.exists() else "missing")