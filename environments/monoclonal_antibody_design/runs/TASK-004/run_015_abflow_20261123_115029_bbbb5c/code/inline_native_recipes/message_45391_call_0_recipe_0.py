import pickle, numpy as np, sys
sys.path.insert(0,'.')
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
e=pep['5bv7']
X=e['X']; S=e['S']
print('type X:',type(X),'len:',len(X) if hasattr(X,'__len__') else None)
print('type S:',type(S),'len:',len(S) if hasattr(S,'__len__') else None)
X0=np.asarray(X[0]); print('X[0] shape:',X0.shape)
from data.vocab import VOCAB
aa=[VOCAB.idx_to_word(int(s)) for s in np.asarray(S).ravel()]
seq=''.join(a if len(a)==1 else '.' for a in aa)
print('decoded S len:',len(aa))
print(seq)
