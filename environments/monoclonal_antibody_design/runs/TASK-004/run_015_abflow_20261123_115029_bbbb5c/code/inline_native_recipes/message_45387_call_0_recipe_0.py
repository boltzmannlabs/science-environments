import pickle, numpy as np
with open('/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','rb') as f:
    pep=pickle.load(f)
print('test.pkl entries:',len(pep),'has 5bv7:', '5bv7' in pep)
if '5bv7' in pep:
    e=pep['5bv7']
    print('entry keys:',list(e.keys()))
    X=e['X']; S=e['S']
    print('X shape:',X.shape,'S shape:',S.shape)
    # S is paratope residue tokens; map indices to AA via VOCAB if possible
    import sys
    sys.path.insert(0,'.')
    try:
        from data.vocab import VOCAB
        aa=[VOCAB.idx_to_word(int(s)) for s in np.asarray(S).ravel()]
        print('S decoded (first 30):',aa[:30])
        print('length:',len(aa))
    except Exception as ex:
        print('vocab decode failed:',ex)
