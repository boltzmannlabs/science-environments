from Bio.PDB import MMCIFParser
from Bio.Data import IUPACData
from pathlib import Path
m={k.upper():v for k,v in IUPACData.protein_letters_3to1.items()}
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/structures/rf1_d5_scfv_pdl1_model_0.cif')
st=MMCIFParser(QUIET=True).get_structure('x',str(p))[0]
for c in st:
 seq=''.join(m.get(r.resname.upper(),'X') for r in c if r.id[0]==' ')
 print(c.id,len(seq),seq[:20],seq[-20:])
