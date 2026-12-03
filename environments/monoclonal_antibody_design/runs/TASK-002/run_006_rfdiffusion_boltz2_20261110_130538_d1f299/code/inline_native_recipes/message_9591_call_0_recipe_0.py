import importlib.util
for m in ['anarci','abnumber','IgFold','biotite']:
 print(m, bool(importlib.util.find_spec(m)))
