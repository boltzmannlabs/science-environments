# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006")))

import pandas as pd, numpy as np
path = str(_PROTEOMICS_INPUT)
samples = ['H1','H2','H3','H4','L1','L2','L3','L4']
cols = ['Protein IDs','Reverse','Contaminant','Only identified by site'] + [f'LFQ intensity {s}' for s in samples]
df = pd.read_csv(path, sep='\t', usecols=cols, low_memory=False, dtype=str)
df = df.rename(columns={f'LFQ intensity {s}': s for s in samples})
print('rows:', len(df))
for c in ['Reverse','Contaminant','Only identified by site']:
    print(c, df[c].value_counts(dropna=False).head(8).to_dict())
X = df[samples].apply(pd.to_numeric, errors='coerce')
print('missing (empty) per sample:')
print((X.isna()).sum())
print('zeros per sample:')
print((X == 0).sum())
print('negative per sample:')
print((X < 0).sum())
print(X.describe().loc[['min','25%','50%','75%','max']].round(3).to_string())
# save cleaned df for next cell
(_PROTEOMICS_WORKDIR / "cache").mkdir(parents=True, exist_ok=True)
df.to_parquet(str(_PROTEOMICS_WORKDIR / "cache" / "pg.parquet"))
print('saved')
