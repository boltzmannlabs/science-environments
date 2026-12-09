import sys
sys.path.insert(0, '/home/boltzmann10/anaconda3/envs/task002_md/lib/python3.12/site-packages')
from pdbfixer import PDBFixer
from openmm.app import PDBFile

RES = "/home/boltzmann10/new_agent_scienece_env/science-environments-pr-bispecific-antibody-design/environments/bispecific_antibody_design/results/TASK-002-tnf-il6r-tandem-scfv-optimization/RUN-20261203-001"
INP = f"{RES}/boltz2/boltz_pdb/1_model_0.pdb"   # assumed model #1 + TNF-alpha
OUT = f"{RES}/md_prep"
import os
os.makedirs(OUT, exist_ok=True)

fixer = PDBFixer(filename=INP)
fixer.findMissingResidues()
fixer.findNonstandardResidues()
fixer.replaceNonstandardResidues()
fixer.findMissingAtoms()
fixer.addMissingAtoms()
fixer.addMissingHydrogens(7.0)
# strip histidine tags and linkers for MD? NO — keep full construct as designed (paper modeled full constructs incl tags)
PDBFile.writeFile(fixer.topology, fixer.positions, open(f"{OUT}/model_1_complex_fixed.pdb", "w"))
print("fixed PDB written; residues:", fixer.topology.getNumResidues(), "atoms:", fixer.topology.getNumAtoms())
