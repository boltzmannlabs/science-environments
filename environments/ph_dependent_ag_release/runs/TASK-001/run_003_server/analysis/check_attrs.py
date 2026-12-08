
from pdbfixer.pdbfixer import PDBFixer
fixer = PDBFixer("inputs/parent_HL.pdb")
attrs = [a for a in dir(fixer) if not a.startswith('_')]
print("\n".join(attrs))
