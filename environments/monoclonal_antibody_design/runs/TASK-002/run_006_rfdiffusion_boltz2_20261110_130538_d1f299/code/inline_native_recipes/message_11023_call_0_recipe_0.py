import importlib.metadata as m
for n in ['prodigy-prot','prodigy','freesasa']:
 try: print(n,m.version(n))
 except Exception as e: print(n,'unavailable')
