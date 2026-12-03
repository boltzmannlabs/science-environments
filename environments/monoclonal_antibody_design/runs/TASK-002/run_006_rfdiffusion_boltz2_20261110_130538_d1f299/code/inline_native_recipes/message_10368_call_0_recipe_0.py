from Bio.PDB import PDBParser
from Bio.Data import IUPACData
from pathlib import Path
map3={k.upper():v for k,v in IUPACData.protein_letters_3to1.items()}
for p in [Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/task002_h5_pdl1_model_0.pdb'),Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/35TL.pdb')]:
 st=PDBParser(QUIET=True).get_structure('x',str(p))[0]; print(p.name)
 for c in st:
  seq=''.join(map3.get(r.resname.upper(),'X') for r in c if r.id[0]==' ')
  print(c.id,len(seq),seq[:20],seq[-20:])
