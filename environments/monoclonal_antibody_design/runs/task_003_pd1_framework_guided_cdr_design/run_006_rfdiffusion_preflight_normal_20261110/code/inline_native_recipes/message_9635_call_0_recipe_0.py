try:
 import prodigy; print(getattr(prodigy,'__version__','unknown'),prodigy.__file__)
except Exception as e: print(e)
