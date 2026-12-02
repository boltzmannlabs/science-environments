from Bio.PDB import PDBParser
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/35TL.pdb'
st=PDBParser(QUIET=True).get_structure('35TL',p)[0]
for c in st:
 rs=[r for r in c.get_residues() if r.id[0]==' ']
 print(c.id,len(rs),rs[0].resname,rs[0].id,rs[-1].resname,rs[-1].id)
