import pickle, numpy as np, sys, os
sys.path.insert(0,os.getcwd())
# locate vocab module
import importlib
for cand in ('models.AbFlow.vocab','utils.vocab','vocab'):
    try:
        m=importlib.import_module(cand); print('found',cand); break
    except Exception as e: pass
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
e=pep['5bv7']
print('X: 19 residues x 14 atoms x 3 = native H3 coordinates present:', np.asarray(e['X']).shape)
print('S tokens:',[int(s) for s in e['S']])
