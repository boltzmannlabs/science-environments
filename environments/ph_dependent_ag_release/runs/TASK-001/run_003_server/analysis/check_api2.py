
import inspect
from pdbfixer.pdbfixer import PDBFixer
print(inspect.getsource(PDBFixer.findMissingAtoms))
print("---")
print(inspect.getsource(PDBFixer.addMissingAtoms))
