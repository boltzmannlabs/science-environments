try:
 import protenix, inspect
 print('module', protenix.__file__)
 print('version', getattr(protenix,'__version__','unknown'))
except Exception as e:
 print(type(e).__name__, e)
