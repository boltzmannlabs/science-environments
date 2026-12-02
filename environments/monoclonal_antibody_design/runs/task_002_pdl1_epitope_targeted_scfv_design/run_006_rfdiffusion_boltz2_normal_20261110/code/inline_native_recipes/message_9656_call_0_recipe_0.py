from Bio.PDB import PDBParser
from pathlib import Path
for p in [Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/structures/reference_5BV7.pdb'),Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/structures/task004_sample9_complex.pdb')]:
 s=PDBParser(QUIET=True).get_structure('x',p)
 print(p.name)
 for c in s.get_chains():
  print(c.id,len([r for r in c if r.id[0]==' ']))
