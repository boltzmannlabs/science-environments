from Bio.PDB import MMCIFParser
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/structures/rf1_d5_scfv_pdl1_model_0.cif'
st=MMCIFParser(QUIET=True).get_structure('x',p)[0]
for c in st:
 rs=[r for r in c if r.id[0]==' ']
 print(c.id,len(rs),[(i+1,r.resname,r.id[1]) for i,r in enumerate(rs[:5])],[(len(rs)-i,r.resname,r.id[1]) for i,r in enumerate(rs[-5:][::-1])])
 print('boundary',[(i+1,r.resname) for i,r in enumerate(rs[112:140],start=112)])
