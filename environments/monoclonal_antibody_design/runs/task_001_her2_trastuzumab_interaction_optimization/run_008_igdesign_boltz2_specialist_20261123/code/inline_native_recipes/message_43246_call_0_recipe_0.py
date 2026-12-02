import json, hashlib
from pathlib import Path
RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
yml = (RUN / "raw/ev0_reference_records/reference_trimer.yaml").read_text()
# extract sequences from the YAML and verify against authoritative inputs
import re
blocks = re.findall(r'id: (\w+)\n      sequence: "([^"]+)"\n      msa: empty', yml)
assert len(blocks) == 3, blocks
HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
VH, VL = cands["reference"]["VH"], cands["reference"]["VL"]
got = dict(blocks)
assert got["C"] == HER2 and got["H"] == VH and got["L"] == VL, "YAML sequences differ from authoritative!"
print("YAML verified: C=HER2(607) H=VH(120) L=VL(107), all byte-identical to authoritative inputs")
print("yaml sha256:", hashlib.sha256((RUN / "raw/ev0_reference_records/reference_trimer.yaml").read_bytes()).hexdigest())
