
from pdbfixer.pdbfixer import PDBFixer
from openmm.app import PDBFile

fixer = PDBFixer("prepared/fixed_HL.pdb")
fixer.findMissingResidues()
fixer.findMissingAtoms()
fixer.addMissingAtoms()
fixer.addMissingHydrogens(7.0)
out_path = "prepared/fixed_HL_repaired.pdb"
with open(out_path, "w") as f:
    PDBFile.writeFile(fixer.topology, fixer.positions, f)
print("Fixed PDB repaired, written to", out_path)
with open(out_path) as f:
    lines = f.readlines()
n_atoms = sum(1 for l in lines if l.startswith(("ATOM","HETATM")))
print("Total atoms:", n_atoms)
