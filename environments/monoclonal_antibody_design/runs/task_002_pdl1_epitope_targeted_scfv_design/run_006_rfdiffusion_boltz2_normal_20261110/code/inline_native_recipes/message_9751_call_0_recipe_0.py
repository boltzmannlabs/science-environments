from Bio.PDB import PDBParser
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/structures/task003_cand2_complex.pdb'
s=PDBParser(QUIET=True).get_structure('x',p)
for c in s[0]:
 print('chain',c.id)
 if c.id=='A':
  print([(r.id[1],r.resname) for r in c if r.id[0]==' '][-30:])
