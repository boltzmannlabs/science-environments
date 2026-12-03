import json
from pathlib import Path
RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
d = RUN / "raw/candidate_yamls"
d.mkdir(parents=True, exist_ok=True)
for c in cands["candidates"]:
    yml = f'version: 1\nsequences:\n  - protein:\n      id: C\n      sequence: "{HER2}"\n      msa: empty\n  - protein:\n      id: H\n      sequence: "{c["VH"]}"\n      msa: empty\n  - protein:\n      id: L\n      sequence: "{c["VL"]}"\n      msa: empty\n'
    (d / f'{c["candidate_id"]}.yaml').write_text(yml)
print("wrote", len(list(d.glob("*.yaml"))), "candidate YAMLs (HER2+VH+VL trimer, same format/flags as EV-0)")
# sanity: VH/VL in yaml match candidates_verified
import re
for c in cands["candidates"]:
    t = (d / f'{c["candidate_id"]}.yaml').read_text()
    assert f'sequence: "{c["VH"]}"' in t and f'sequence: "{c["VL"]}"' in t
print("verified all 8 candidate YAML sequences match candidates_verified.json")
