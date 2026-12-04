# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005")))

import pandas as pd, numpy as np
p=str(_PROTEOMICS_INPUT)
d=pd.read_csv(p,sep='\t',low_memory=False)
samples=['H1','H2','H3','L1','L2','L3']
print('shape',d.shape,'duplicate Protein IDs',d['Protein IDs'].duplicated().sum())
for flag in ['Reverse','Contaminant','Only identified by site']:
 print(flag,d[flag].value_counts(dropna=False).to_dict())
print('flag overlaps',d[['Reverse','Contaminant','Only identified by site']].notna().sum(axis=1).value_counts().to_dict())
keep=d[['Reverse','Contaminant','Only identified by site']].isna().all(axis=1)
d=d.loc[keep].copy();print('after cleaning',len(d))
for prefix in ['LFQ intensity','Intensity','iBAQ']:
 cols=[f'{prefix} {s}' for s in samples]
 x=d[cols].apply(pd.to_numeric,errors='coerce').replace(0,np.nan)
 print('\n',prefix, 'detected',x.notna().sum().to_dict());print('median logs',np.log2(x).median().round(3).to_dict())
 print('detection count H vs L',pd.crosstab(x[cols[:3]].notna().sum(axis=1),x[cols[3:]].notna().sum(axis=1)).to_string())
 print('log correlations',np.log2(x).corr().round(3).to_string())
 if prefix=='LFQ intensity':
  for n in ['HUMAN','ECOLI']:
   hit=d['Fasta headers'].fillna('').str.contains(n,case=False,regex=False)
   y=np.log2(x[hit]);print(n, 'count',int(hit.sum()),'median logs',y.median().round(3).to_dict())
  print('header examples',d['Fasta headers'].dropna().head(3).tolist())
  print('species patterns',d['Fasta headers'].fillna('').str.extract(r'_([A-Z]+)\b')[0].value_counts().head(12).to_dict())
