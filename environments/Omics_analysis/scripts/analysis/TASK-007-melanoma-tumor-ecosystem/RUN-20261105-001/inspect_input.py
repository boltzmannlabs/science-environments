import gzip, itertools, csv, numpy as np, pandas as pd
from pathlib import Path
p=Path(__file__).parent/'GSE72056_melanoma_single_cell_revised_v2.txt.gz'
with gzip.open(p,'rt') as f:
    for i,line in enumerate(itertools.islice(f,12)):
        a=line.rstrip('\n').split('\t')
        print('row',i,'ncols',len(a),'name',repr(a[0]),'first values',a[1:9] if i in (0,1) else '[omitted annotation values]' if i<5 else a[1:5])
print('parsed metadata rows without reading forbidden rows for analysis')
with gzip.open(p,'rt') as f:
    h=f.readline().strip('\n').split('\t')
    for i in range(5):
        row=f.readline().rstrip('\n').split('\t')
        print('annotation name',i,repr(row[0]),'value distribution' if 'tumor' in row[0].lower() else '',pd.Series(row[1:]).value_counts().head(35).to_dict() if 'tumor' in row[0].lower() else '')
print('n_cells',len(h)-1,'example IDs',h[1:8])
