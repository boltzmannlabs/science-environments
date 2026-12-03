from Bio.PDB import PDBParser
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/structures')
for p in sorted(R.glob('*.pdb')):
 s=PDBParser(QUIET=True).get_structure('x',p); print(p.name,[(c.id,len([r for r in c if r.id[0]==' '])) for c in s.get_chains()])
