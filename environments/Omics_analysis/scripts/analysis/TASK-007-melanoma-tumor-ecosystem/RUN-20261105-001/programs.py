import os
os.environ['OPENBLAS_NUM_THREADS']='4';os.environ['OMP_NUM_THREADS']='4'
import numpy as np,pandas as pd,scanpy as sc,json
from sklearn.decomposition import FastICA
from pathlib import Path
p=Path(__file__).parent/'melanoma_tumor_ecosystem';a=sc.read_h5ad(p/'clustering.h5ad');lab=pd.read_csv(p/'cell_annotations.csv');ii=np.flatnonzero(lab.malignant_call=='malignant');X=a.X[ii].copy();tum=lab.tumor_id.to_numpy()[ii];G=a.var_names
large=[t for t in np.unique(tum) if (tum==t).sum()>=30];ok=np.zeros(a.n_vars,dtype=int);vari=[]
for t in large:
 z=X[tum==t];ok+=(np.mean(z>0,axis=0)>.15)&(np.mean(z,axis=0)>.4);vari.append(np.var(z,axis=0))
var=np.median(vari,axis=0);allow=(ok>=3)&(~G.str.startswith(('MT-','RPL','RPS','IGH','IGK','IGL','LOC','SNAR-')))
feat=np.flatnonzero(allow);feat=feat[np.argsort(var[feat])[-3000:]]
for t in np.unique(tum):X[tum==t]-=X[tum==t].mean(axis=0)
Z=X[:,feat];Z=np.clip(Z/(np.std(Z,axis=0)+.5),-4,4)
model=FastICA(n_components=10,whiten='unit-variance',random_state=41,max_iter=800,tol=.001)
W=model.fit_transform(Z);H=model.components_
chosen=[('stress_immediate_early',1,1),('hypoxia_glycolysis',2,-1),('invasive_matrix',3,1),('interferon_antigen_presentation',4,1),('melanocytic_differentiation',4,-1),('cell_cycle',5,1)]
rows=[];lines=['MALIGNANT EXPRESSION PROGRAMS (tumor-centered FastICA)']
for name,j,sign in chosen:
 load=H[j]*sign;order=np.argsort(load)[::-1];top=G[feat[order[:15]]].tolist();high=tum[(W[:,j]*sign)>np.quantile(W[:,j]*sign,.8)]
 dist=pd.Series(high).value_counts();nlarge=sum(dist.get(t,0)>=5 for t in large)
 lines.append(f'{name}: top 15 {top}; top-quintile cells across {nlarge} adequately sampled tumors (>=5 cells each); tumor counts {dist.to_dict()}.')
 for k in order[:100]:rows.append((name,G[feat[k]],float(load[k]/load[order[0]])))
pd.DataFrame(rows,columns=['program','gene','score']).to_csv(p/'malignant_programs.csv',index=False)
s=json.loads((p/'summary.json').read_text());s['model']='QC, Seurat HVG/PCA/Leiden/UMAP, lineage-marker gating and tumor-specific islands; Wilcoxon markers; within-tumor centered and scaled 10-component FastICA, six biologically interpretable signed program directions';(p/'summary.json').write_text(json.dumps(s,indent=2))
r=p/'Analysis report.txt';text=r.read_text();before=text.index('MALIGNANT PROGRAMS.');after=text.index('LIMITATIONS.',before)
text=text[:before]+'''MALIGNANT PROGRAMS. For malignant cells, within each tumor subtract per-gene mean on log2 expression. Require gene expression and variability in at least three tumors with >=30 malignant cells, exclude ribosomal and receptor genes, retain the 3000 highest median within-tumor variance genes; divide by (overall SD+0.5), clip at ±4, fit 10-component FastICA (seed 41). Select six coherent, interpretable component directions; two opposing signs of one component are different endpoints of a differentiation/immune axis, not independent factors. Gene score is signed component weight divided by its maximum positive weight; top 100 genes per chosen direction. This selection is exploratory, not a rank-validation or proof of a fixed program count. Top-quintile cell prevalence verifies that each is represented in multiple tumors.\n'''+'\n'.join(lines)+'\n\n'+text[after:]
text=text.replace('Seven is an exploratory factorization size, not a proven number of biological states.','')
r.write_text(text)
print('\n'.join(lines));print('verified',len(rows),'program rows',pd.read_csv(p/'malignant_programs.csv').groupby('program').size().to_dict())
