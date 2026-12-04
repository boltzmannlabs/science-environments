# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007")))

import numpy as np, pandas as pd
p=str(_PROTEOMICS_INPUT)
d=pd.read_csv(p,sep='\t',low_memory=False)
flags=['Reverse','Potential contaminant','Only identified by site']
clean=d.loc[~d[flags].eq('+').any(axis=1)].copy()
cols=[x for x in d if x.startswith('LFQ intensity ')]
vals=clean[cols].astype(float).replace(0,np.nan)
ups=clean['Fasta headers'].fillna('').str.contains('_UPS',regex=False)
print('clean',len(clean),'ups',ups.sum(),'duplicate IDs',clean['Protein IDs'].duplicated().sum())
print('sample: nonUPS detection, median(log2), UPS detection, UPS median(log2), all detection')
for amount in (50,125,250,500,2500,5000,12500,25000,50000):
 for rep in (1,2,3):
  c=f'LFQ intensity {amount}amol_{rep}'; v=np.log2(vals[c])
  print(amount,rep,int(v[~ups].notna().sum()),round(v[~ups].median(),3),int(v[ups].notna().sum()),round(v[ups].median(),3),int(v.notna().sum()))
for key,hi,lo in [('C1',25000,2500),('C2',5000,500),('C3',2500,500)]:
 a=np.log2(vals[[f'LFQ intensity {hi}amol_{i}' for i in (1,2,3)]].to_numpy());b=np.log2(vals[[f'LFQ intensity {lo}amol_{i}' for i in (1,2,3)]].to_numpy())
 na=np.isfinite(a).sum(axis=1);nb=np.isfinite(b).sum(axis=1)
 print('\n',key,'det_counts UPS/nonUPS')
 for cl,msk in [('UPS',ups.to_numpy()),('yeast',~ups.to_numpy())]:
  print(cl,pd.crosstab(na[msk],nb[msk]).to_string())
  fully=msk&(na==3)&(nb==3)
  lfc=np.nanmean(a[fully],axis=1)-np.nanmean(b[fully],axis=1)
  print('full n',sum(fully),'fc median/q10/q90',np.quantile(lfc,[.5,.1,.9]).round(3),'fc>1',sum(lfc>1),'fc<-1',sum(lfc< -1))
