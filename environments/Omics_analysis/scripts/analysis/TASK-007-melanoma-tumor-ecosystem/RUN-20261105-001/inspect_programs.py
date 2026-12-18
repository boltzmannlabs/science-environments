import os
os.environ['OPENBLAS_NUM_THREADS']='4';os.environ['OMP_NUM_THREADS']='4'
import numpy as np,pandas as pd,scanpy as sc
from sklearn.decomposition import FastICA
from pathlib import Path
p=Path(__file__).parent/'melanoma_tumor_ecosystem';a=sc.read_h5ad(p/'clustering.h5ad'); lab=pd.read_csv(p/'cell_annotations.csv');ii=np.flatnonzero(lab.malignant_call=='malignant');X=a.X[ii].copy();tum=lab.tumor_id.to_numpy()[ii];G=a.var_names
large=[t for t in np.unique(tum) if (tum==t).sum()>=30];print('large',large)
# genes must be appreciably expressed in at least 3 well sampled tumors
ok=np.zeros(a.n_vars,dtype=int);vari=[]
for t in large:
 z=X[tum==t];ok+=(np.mean(z>0,axis=0)>.15)&(np.mean(z,axis=0)>.4)
 vari.append(np.var(z,axis=0))
var=np.median(vari,axis=0);allow=(ok>=3)&(~G.str.startswith(('MT-','RPL','RPS','IGH','IGK','IGL','LOC','SNAR-')))
feat=np.flatnonzero(allow);feat=feat[np.argsort(var[feat])[-3000:]];print('features',len(feat))
for t in np.unique(tum):
 ix=tum==t;X[ix]-=X[ix].mean(axis=0)
Z=X[:,feat];sd=np.std(Z,axis=0);Z=np.clip(Z/(sd+.5),-4,4)
model=FastICA(n_components=10,whiten='unit-variance',random_state=41,max_iter=800,tol=.001)
W=model.fit_transform(Z);H=model.components_
for j in range(H.shape[0]):
 for sign in [1,-1]:
  top=G[feat[np.argsort(H[j]*sign)[-20:][::-1]]].tolist();s=W[:,j]*sign;hi=tum[s>np.percentile(s,80)];print('ICA',j,sign,top,'high',pd.Series(hi).value_counts().head(6).to_dict())
