import importlib.metadata as m
for pkg in ['abnumber','anarci','biopython','numpy','mdtraj']:
 try: print(pkg,m.version(pkg))
 except Exception as e: print(pkg,'unknown')
