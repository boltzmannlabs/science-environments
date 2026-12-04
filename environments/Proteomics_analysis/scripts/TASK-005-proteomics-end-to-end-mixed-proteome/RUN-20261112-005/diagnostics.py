# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005")))

import pandas as pd, numpy as np
from scipy.stats import median_abs_deviation
p=str(_PROTEOMICS_INPUT)
d=pd.read_csv(p,sep='\t',low_memory=False)
d=d.loc[d[['Reverse','Contaminant','Only identified by site']].isna().all(axis=1)].copy()
s=['H1','H2','H3','L1','L2','L3']
sp=d['Fasta headers'].fillna('').str.extract(r'_([A-Z]+)\b')[0]
for prefix in ['LFQ intensity','Intensity']:
 cols=[f'{prefix} {v}' for v in s]
 x=np.log2(d[cols].replace(0,np.nan).astype(float));complete=x.notna().all(axis=1)
 human=sp.eq('HUMAN'); coli=sp.eq('ECOLI')
 print('\n',prefix,'complete human/coli',int((complete&human).sum()),int((complete&coli).sum()))
 anchor=x.loc[human&complete].median(); print('human complete anchor',anchor.round(3).to_dict())
 for mask,name in [(human,'human'),(coli,'coli')]:
  for label,y in [('unadjusted',x),('human-normalized',x-anchor)]:
   c=complete&mask
   fc=y.loc[c,cols[:3]].mean(axis=1)-y.loc[c,cols[3:]].mean(axis=1)
   print(name,label,'fc median',round(fc.median(),3),'mad',round(median_abs_deviation(fc),3),'quantiles',fc.quantile([.05,.25,.5,.75,.95]).round(3).to_dict())
  counts=x.loc[mask,cols].notna();print('counts 0/1/2/3 H',counts[cols[:3]].sum(axis=1).value_counts().sort_index().to_dict(),'L',counts[cols[3:]].sum(axis=1).value_counts().sort_index().to_dict())
  print('complete n',int((complete&mask).sum()),'only H 3/0',int((mask & counts[cols[:3]].all(axis=1) & ~counts[cols[3:]].any(axis=1)).sum()),'only L 0/3',int((mask & counts[cols[3:]].all(axis=1) & ~counts[cols[:3]].any(axis=1)).sum()))
