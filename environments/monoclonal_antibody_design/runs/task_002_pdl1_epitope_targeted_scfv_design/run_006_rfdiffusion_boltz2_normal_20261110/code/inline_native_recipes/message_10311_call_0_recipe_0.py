mods=['freesasa','mdtraj','Bio','abnumber','dockq']
for m in mods:
 try:
  x=__import__(m); print(m,'OK',getattr(x,'__version__',''))
 except Exception as e: print(m,'NO',type(e).__name__,e)
