import Bio,numpy,freesasa,DockQ
print('Bio',Bio.__version__)
print('numpy',numpy.__version__)
print('freesasa',getattr(freesasa,'__version__','unknown'))
print('DockQ',getattr(DockQ,'__version__','imported'))
