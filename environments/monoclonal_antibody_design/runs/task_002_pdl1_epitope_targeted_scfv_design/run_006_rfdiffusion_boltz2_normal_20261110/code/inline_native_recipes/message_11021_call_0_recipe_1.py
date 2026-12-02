import abnumber
print('abnumber',getattr(abnumber,'__version__','unknown'))
try:
 import anarci
 print('anarci',getattr(anarci,'__version__','unknown'))
except Exception as e: print(type(e).__name__,e)
