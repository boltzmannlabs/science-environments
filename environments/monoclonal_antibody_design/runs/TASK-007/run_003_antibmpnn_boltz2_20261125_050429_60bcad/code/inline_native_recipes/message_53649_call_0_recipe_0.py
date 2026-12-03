from sci_tools import terminal
# G1 and G3 are done. Now fix G2 (ProteinMPNN). The issue is that protein_mpnn_run.py
# expects --folder_with_pdbs_path (a directory with PDB files), not --pdb_path.
# Let me check if it supports --pdb_path
r = terminal("grep -n 'pdb_path\\|folder_with_pdbs_path' /home/boltzmann10/feb_work/ProteinMPNN/protein_mpnn_run.py | head -20")
print(r["output"])
