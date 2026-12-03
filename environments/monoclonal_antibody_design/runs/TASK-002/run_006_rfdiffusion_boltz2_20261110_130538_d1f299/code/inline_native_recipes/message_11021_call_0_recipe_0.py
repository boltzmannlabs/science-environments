try:
 import freesasa
 print('module',freesasa.__file__)
 print('version',getattr(freesasa,'__version__','unknown'))
except Exception as e: print(type(e).__name__,e)
