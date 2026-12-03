from pathlib import Path
from Bio.PDB import PDBParser
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
for p in [Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/35TL.pdb'),Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/task002_h5_pdl1_model_0.pdb')]:
 st=PDBParser(QUIET=True).get_structure('x',str(p))[0]
 print('\n',p.name)
 for c in st:
  seq=''.join(AA3.get(r.resname,'X') for r in c if r.id[0]==' ')
  print(c.id,len(seq),seq[:25],seq[-15:])
