# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004")))

import csv, math, collections, statistics, numpy as np
from pathlib import Path
src=Path(str(_PROTEOMICS_INPUT))
with src.open(newline='') as f:
 rdr=csv.DictReader(f); cols=rdr.fieldnames; rows=list(rdr)
samples=cols[3:]
unique=[r for r in rows if len(r['Proteins'].split(';'))==1]
shared=[r for r in rows if len(r['Proteins'].split(';'))>1]
groups=collections.defaultdict(list)
for r in unique: groups[r['Proteins']].append(r)
X=np.array([[float(r[c]) if r[c] else np.nan for c in samples] for r in unique]); LX=np.log2(X)
counts=np.array([len(v) for v in groups.values()]); obs=np.sum(np.isfinite(LX),axis=0)
med=np.nanmedian(LX,axis=1); center=LX-med[:,None]
res=[]; profiles=[]; miss=[]
for protein,rr in groups.items():
 idx=[unique.index(r) for r in rr]; y=LX[idx]; base=np.nanmedian(y,axis=1); offsets=np.nanmedian(y-base[:,None],axis=0); deviation=y-base[:,None]-offsets[None,:]
 res.append(np.nanmedian(np.abs(deviation))); profiles.append(offsets);miss.append(np.sum(np.isfinite(y),axis=0))
res=np.array(res);miss=np.array(miss)
print('rows',len(rows),'unique',len(unique),'shared',len(shared),'proteins',len(groups),'columns',cols)
print('unique peptide count per protein',np.percentile(counts,[0,10,25,50,75,90,100]),'singletons',sum(counts==1))
print('observed unique peptides per sample',obs,'missing percent',np.round(100*(1-obs/len(unique)),2))
print('protein x sample min unique observed',miss.min(),'cells with one unique peptide',np.sum(miss==1),'zero',np.sum(miss==0))
print('median peptide residual per protein percentile',np.percentile(res,[0,25,50,75,90,95,99,100]))
print('peptide intensity log2 quantiles',np.nanpercentile(LX,[0,1,10,50,90,99,100]))
print('nonpositive',np.sum(X<=0),'duplicate peptide IDs',len(unique)-len(set(r['Peptide_ID'] for r in unique)))
