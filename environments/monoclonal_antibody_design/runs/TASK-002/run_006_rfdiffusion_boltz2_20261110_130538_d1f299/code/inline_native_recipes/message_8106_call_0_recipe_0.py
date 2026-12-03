from Bio.PDB import PDBParser
p = PDBParser(QUIET=True)
struct = p.get_structure("h5", "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/evidence/reference/task002_h5_pdl1_model_0.pdb")
ch = list(struct.get_chains())[0]
for r in list(ch.get_residues())[:5]:
    print(repr(r.get_id()), repr(r.get_resname()), [a.get_id() for a in r.get_atoms()][:5])
