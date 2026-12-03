import pickle, numpy as np, sys, os
sys.path.insert(0,os.getcwd())
from data.pdb_utils import VOCAB
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
e=pep['5bv7']
seq=''.join(VOCAB.idx_to_symbol(int(s)) for s in e['S'])
print('cached 5bv7 pep S sequence:',seq,'len:',len(seq))
