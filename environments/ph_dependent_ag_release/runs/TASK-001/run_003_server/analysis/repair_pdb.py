
from pdbfixer.pdbfixer import PDBFixer
from openmm.app import PDBFile
import openmm

fixer = PDBFixer("inputs/parent_HL.pdb")
fixer.findMissingResidues()
fixer.findMissingAtoms()
fixer.addMissingAtoms()
fixer.addMissingHydrogens(7.0)
out_path = "prepared/parent_HL_repaired.pdb"
# Write PDB using openmm
with open(out_path, "w") as f:
    PDBFile.writeFile(fixer.topology, fixer.positions, f)
print("Repaired PDB written to", out_path)
with open(out_path) as f:
    lines = f.readlines()
n_atoms = sum(1 for l in lines if l.startswith(("ATOM","HETATM")))
print("Total atoms:", n_atoms)
from collections import defaultdict
res_atoms = defaultdict(set)
for l in lines:
    if l.startswith("ATOM"):
        ch = l[21]; rn = int(l[22:26]); res = l[17:20].strip(); atom = l[12:16].strip()
        res_atoms[(ch,rn,res)].add(atom)
for key in [("L",1,"ILE"),("L",26,"GLN"),("L",29,"ARG")]:
    if key in res_atoms:
        print(key, "atoms:", len(res_atoms[key]))
