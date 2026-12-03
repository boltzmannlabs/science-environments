from sci_tools import terminal
out = terminal("""grep '^CHAIN' /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/reference_structure_6MI2.pdb
echo '--- headers ---'; head -20 /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/reference_structure_6MI2.pdb | grep -E 'HEADER|TITLE|COMPND' 
echo '--- residue sample ---'; grep -m3 '^ATOM' /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/inputs/reference_structure_6MI2.pdb | awk '{print $5, $6, $8, $22}'""")
print(out["output"][:1500])
