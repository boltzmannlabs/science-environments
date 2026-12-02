from sci_tools import terminal
# The ProteinMPNN script has a bug: line 26 uses args.folder_with_pdbs_path which is None
# when --pdb_path is used. I need to create a directory with the PDB file and use --folder_with_pdbs_path
# OR I can just run G2 with AntiBMPNN instead (which already works) and skip G2.
# 
# Actually, the task says "Run separate configurations allowing edits at CDR1 positions 26–33, 
# or CDR3 positions 97, 101, 103, 104, 105, and 106."
# G1 = CDR1 via AntiBMPNN (done)
# G2 = CDR3 via ProteinMPNN (failed due to script bug)
# G3 = CDR3 via AntiBMPNN (done)
#
# Since G2 failed due to a script bug, I can either:
# 1. Fix the script (create a PDB directory)
# 2. Skip G2 and note it as a failed alternative
#
# Let me try option 1 - create a directory with the PDB and use --folder_with_pdbs_path

import os
prep_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"
g2_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g2_cdr3_pmpnn"
os.makedirs(g2_dir, exist_ok=True)

# Copy the PDB to a directory for ProteinMPNN
import shutil
shutil.copy2(f"{prep_dir}/frozen_parent_model.pdb", f"{g2_dir}/frozen_parent_model.pdb")

print(f"PDB copied to {g2_dir}")
print(os.listdir(g2_dir))
