from sci_tools import terminal
# G1 and G3 both succeeded! The output is in 'seqs/' not 'out/'
# Now I need to fix the ProteinMPNN (G2) issue. The problem is that protein_mpnn_run.py
# uses args.folder_with_pdbs_path which is None when --pdb_path is used.
# Let me check if there's a way to pass the PDB path correctly

r = terminal("head -50 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa 2>/dev/null || head -50 '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/02_generation/g1_cdr1_antibmpnn/seqs/frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa'")
print(r["output"][:3000])
