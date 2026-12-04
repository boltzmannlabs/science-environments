old_model=model
def model(y):
 keep=np.isfinite(y).any(axis=1)
 return old_model(y[keep])
models={};allw=[]
for p,rr in groups.items():
 y=np.log2(np.array([[float(r[c]) if r[c] else np.nan for c in samples] for r in rr])); t,w,e=model(y);models[p]=t;allw.extend(w)
print('NaN outputs',sum(not np.all(np.isfinite(t)) for t in models.values()),'weights quantiles',np.percentile(allw,[0,1,5,10,25,50,75,100]));print('downweighted <.25',sum(np.array(allw)<.25),'out of',len(allw));print('output ranges',np.min(list(models.values())),np.max(list(models.values())))