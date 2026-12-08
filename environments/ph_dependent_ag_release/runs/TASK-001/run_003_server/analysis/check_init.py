
import inspect
from pdbfixer.pdbfixer import PDBFixer
src = inspect.getsource(PDBFixer.__init__)
print(src[:2000])
