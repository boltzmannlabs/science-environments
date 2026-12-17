
from pdbfixer.pdbfixer import PDBFixer
fixer = PDBFixer.__new__(PDBFixer)
methods = [m for m in dir(PDBFixer) if not m.startswith('_')]
print("\n".join(methods))
