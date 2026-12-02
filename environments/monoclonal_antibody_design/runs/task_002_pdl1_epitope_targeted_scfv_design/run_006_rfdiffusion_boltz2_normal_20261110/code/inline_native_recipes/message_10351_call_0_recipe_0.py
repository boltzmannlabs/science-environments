from Bio.PDB import PDBParser,MMCIFParser
from pathlib import Path
files=[Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/reference/task002_h5_pdl1_model_0.pdb'),Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_benchmarks_agent_scientist/none')]
for f in files:
 if not f.exists(): continue
 st=PDBParser(QUIET=True).get_structure('x',str(f))[0]
 print(f)
 for c in st:
  residues=[r for r in c.get_residues() if r.id[0]==' ']
  print(c.id,len(residues),residues[0].resname,residues[0].id,residues[-1].id)
