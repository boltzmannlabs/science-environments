for p in ['YBR042W','YBR032W','YBR001W']:
 rr=groups[p]; y=np.log2(np.array([[float(r[c]) if r[c] else np.nan for c in samples] for r in rr]));
 with warnings.catch_warnings():
  warnings.simplefilter('ignore',RuntimeWarning)
  z=y-np.nanmedian(y,axis=1)[:,None]; pro=np.nanmedian(z,axis=0)
 print(p,'consensus',np.round(pro,2)); print('peptide centered patterns',np.round(z,2).tolist())
