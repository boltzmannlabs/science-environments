for m in ['lddt','pdb_numpy','biotite','MDAnalysis','freesasa']:
 try:
  x=__import__(m);print(m,'OK',getattr(x,'__version__',''))
 except Exception as e:print(m,'NO',type(e).__name__)
