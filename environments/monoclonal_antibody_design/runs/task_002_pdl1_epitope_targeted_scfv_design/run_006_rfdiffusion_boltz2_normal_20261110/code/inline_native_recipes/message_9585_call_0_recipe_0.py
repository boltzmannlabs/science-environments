import importlib.util
for m in ['DockQ','dockq','Bio','numpy','mdtraj']:
 print(m, bool(importlib.util.find_spec(m)))
