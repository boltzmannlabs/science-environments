import gzip, pandas as pd
from pathlib import Path
p=Path(__file__).parent/'input'
for f in sorted(p.glob('*.gz')):
 print('\n',f.name, f.stat().st_size)
 with gzip.open(f,'rt') as h:
  for _ in range(4): print(repr(h.readline()[:250]))
meta=pd.read_csv(p/'GSE96583_batch2.total.tsne.df.tsv.gz',sep='\t',index_col=0)
print('\nMETA',meta.shape,meta.columns.tolist(),meta.isna().sum().to_dict())
for col in meta:
 print(col,meta[col].value_counts(dropna=False).head(25).to_dict())
for f in ['GSM2560248_barcodes.tsv.gz','GSM2560249_barcodes.tsv.gz']:
 b=pd.read_csv(p/f,sep='\t',header=None)[0]; print('BARCODES',f,len(b),'overlap',len(set(b)&set(meta.index)), 'uniques',b.nunique())
print('meta index unique',meta.index.nunique(),'dups',meta.index.duplicated().sum())
