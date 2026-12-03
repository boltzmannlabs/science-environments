import sys, os
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src")
sys.path.insert(0, "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/code")
from igdesign.data.pdb_parser import three2one
from make_seqres import parse_seq
PDB = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs/6hhc_seqres.pdb"
chains = parse_seq(PDB)
for ch in ["A","B"]:
    seq = "".join(three2one(resi) for (_, _), resi in chains[ch])
    print(f"chain {ch} ({len(seq)}): {seq}")
