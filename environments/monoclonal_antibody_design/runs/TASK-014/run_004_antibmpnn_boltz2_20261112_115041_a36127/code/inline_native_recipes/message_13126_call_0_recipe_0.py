import sys
sys.path.insert(0, "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/code")
from make_seqres import parse_seq
PDB = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/inputs/6hhc_seqres.pdb"
from igdesign import three2one  # may not exist; fallback below
