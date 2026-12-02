import importlib.metadata as m
for pkg in ['biopython','numpy','parallelbar']:
 try: print(pkg,m.version(pkg))
 except Exception as e: print(pkg,'unknown')
