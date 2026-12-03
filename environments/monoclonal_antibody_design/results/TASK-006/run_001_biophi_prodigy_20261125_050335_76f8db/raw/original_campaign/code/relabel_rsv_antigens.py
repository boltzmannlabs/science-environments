#!/usr/bin/env python
"""Relabel RSV antigen single-chain files: 7LUC chain A -> chain T (run 1), chain B -> chain T (run 2).
Avoids PPIFlow chain-ID collision when antibody heavy chain is 'A' and antigen chain is also 'A'/'B'
(B collides with nothing but keep convention T=target like the smoke test)."""
from pathlib import Path
from Bio.PDB import PDBParser, PDBIO
import hashlib

GEN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfA/generation_inputs")
parser = PDBParser(QUIET=True)
out = {}
for src, dst in [("ag_rsv_7luc_A.pdb", "ag_rsv_7luc_A_relabel_T.pdb"), ("ag_rsv_7luc_B.pdb", "ag_rsv_7luc_B_relabel_T.pdb")]:
    s = parser.get_structure("s", GEN / src)
    for model in s:
        for ch in model:
            if ch.id in ("A", "B"):
                ch.id = "T"
    io = PDBIO(); io.set_structure(s)
    io.save(str(GEN / dst))
    out[dst] = hashlib.sha256((GEN / dst).read_bytes()).hexdigest()
print(out)
