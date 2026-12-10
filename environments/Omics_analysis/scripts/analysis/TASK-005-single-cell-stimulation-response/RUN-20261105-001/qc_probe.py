import pandas as pd, numpy as np, gzip
from scipy.io import mmread
from pathlib import Path
p=Path(__file__).parent/'input'
genes=pd.read_csv(p/'GSE96583_batch2.genes.tsv.gz',sep='\t',header=None,names=['ensembl','symbol'])
print('genes',genes.shape,'symbols missing',genes.symbol.isna().sum(),'duplicates',genes.symbol.duplicated().sum(),'examples',genes.head().to_string(index=False))
m=pd.read_csv(p/'GSE96583_batch2.total.tsne.df.tsv.gz',sep='\t',index_col=0)
mt=genes.symbol.astype(str).str.startswith('MT-').to_numpy()
for gsm,suffix,condition in [('GSM2560248','2.1','ctrl'),('GSM2560249','2.2','stim')]:
 with gzip.open(p/f'{gsm}_{suffix}.mtx.gz','rb') as h: x=mmread(h).tocsr().T.tocsr()
 b=pd.read_csv(p/f'{gsm}_barcodes.tsv.gz',sep='\t',header=None)[0]
 mm=m.loc[b.to_numpy()]
 print('metadata stim vs file',pd.crosstab(mm.stim,columns='n').to_string()); print('mt features',mt.sum()); assert x.shape==(len(b),len(genes))
 q=pd.DataFrame({'donor':mm.ind.to_numpy(),'cell':mm.cell.to_numpy(),'mult':mm.multiplets.to_numpy(),'counts':np.asarray(x.sum(axis=1)).ravel(),'genes':np.diff(x.indptr),'mt':np.asarray(x[:,mt].sum(axis=1)).ravel()/np.maximum(1,np.asarray(x.sum(axis=1)).ravel())})
 print('\n',condition,x.shape,'integer',np.all(x.data==np.floor(x.data)),'max',x.data.max());print(q.groupby('mult')[['counts','genes','mt']].quantile([.01,.05,.5,.95,.99]).to_string());print('donor x cell',pd.crosstab(q.donor,q.cell).to_string());print('singlets qc <200 genes',((q.mult=='singlet')&(q.genes<200)).sum(),'mt >20%',((q.mult=='singlet')&(q.mt>.2)).sum())
