#!/usr/bin/env python3
"""Extract verified VH(122)/VL(107) variable domains from the prepared 5I5K HLB PDB."""
import subprocess, json, sys

RUN = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
PDB = RUN + "/inputs/5i5k_HLB.pdb"
HELPER = "/home/boltzmann10/.sci/skills/fixed-framework-cdr-design/scripts/extract_antibody_vhvl_from_pdb.py"
out = subprocess.check_output(["/home/boltzmann10/anaconda3/bin/python", HELPER, PDB], text=True)
seqs = {}
cur = None
for line in out.splitlines():
    if line.startswith("Chain "):
        cur = line.split(":")[0].split()[1]
        seqs[cur] = ""
    elif cur and line.strip() and all(c in "ACDEFGHIKLMNPQRSTVWY" for c in line.strip()):
        seqs[cur] += line.strip()
vh, vl = seqs["H"][:122], seqs["L"][:107]
assert len(vh) == 122 and len(vl) == 107, (len(vh), len(vl))
assert vh[25:33] == "GYIFSNYW", vh[25:33]
assert vh[50:58] == "ILPGSGST", vh[50:58]
assert vh[96:111] == "ARYFFGSSPNWYFDV", vh[96:111]
print("VH len", len(vh), "VL len", len(vl))
print("VH", vh)
print("VL", vl)
json.dump({"vh": vh, "vl": vl, "source": PDB, "chain_heavy": "H", "chain_light": "L",
           "note": "variable domains from ATOM CA records; native CDRs verified at 1-based VH 26-33/51-58/97-111"},
          open(RUN + "/analysis/reference_domains.json", "w"), indent=2)
