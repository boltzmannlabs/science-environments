def model(y):
 with warnings.catch_warnings():
  warnings.simplefilter('ignore',RuntimeWarning)
  # Alternating robust medians, robust to missing observations and bad peptides.
  b=np.nanmedian(y,axis=1); t=np.zeros(y.shape[1]);
  for it in range(25):
   t1=np.nanmedian(y-b[:,None],axis=0)
   b1=np.nanmedian(y-t1[None,:],axis=1)
   if max(np.max(abs(t1-t)),np.max(abs(b1-b)))<1e-6: break
   t,b=t1,b1
  dev=y-b[:,None]-t[None,:]
  err=np.nanmedian(np.abs(dev),axis=1)
  n=np.sum(np.isfinite(y),axis=1)
  # discount discordant peptides; preserve sparse peptides when necessary.
  pw=1/(1+(np.maximum(0,err-.12)/.32)**4)
  pw=np.where(n<3,np.minimum(pw,.45),pw)
  for it in range(40):
   r=y-b[:,None]-t[None,:]
   rw=np.minimum(1,.40/np.maximum(1e-8,np.abs(r)))
   w=np.where(np.isfinite(y),pw[:,None]*rw,0.)
   t1=np.nansum(np.where(np.isfinite(y),w*(y-b[:,None]),0.),axis=0)/np.sum(w,axis=0)
   b1=np.nansum(np.where(np.isfinite(y),w*(y-t1[None,:]),0.),axis=1)/np.sum(w,axis=1)
   if max(np.max(abs(t1-t)),np.max(abs(b1-b)))<1e-7: break
   t,b=t1,b1
  return t+np.median(b),pw,err
models={}; allw=[]; pred=[]
for p,rr in groups.items():
 y=np.log2(np.array([[float(r[c]) if r[c] else np.nan for c in samples] for r in rr]))
 t,w,e=model(y);models[p]=t;allw.extend(w)
print('weights percentiles',np.percentile(allw,[0,1,5,10,25,50,75,100]))
print('downweighted < .25',sum(np.array(allw)<.25),'out of',len(allw))
print('output ranges',np.min(list(models.values())),np.max(list(models.values())))
print('example',[(p,np.round(models[p]-np.mean(models[p]),2).tolist()) for p in ['YBR042W','YBR032W','YBR001W']])
