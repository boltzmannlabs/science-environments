# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007")))

import numpy as np, pandas as pd
from scipy.stats import t
from scipy.special import polygamma, digamma
from scipy.optimize import brentq
p=str(_PROTEOMICS_INPUT)
d=pd.read_csv(p,sep='\t',low_memory=False);d=d.loc[~d[['Reverse','Potential contaminant','Only identified by site']].eq('+').any(axis=1)].copy()
col=[c for c in d if c.startswith('LFQ intensity ')]; v=np.log2(d[col].astype(float).replace(0,np.nan)); ups=d['Fasta headers'].fillna('').str.contains('_UPS',regex=False).to_numpy()
# non-UPS medians across robust widely detected reference proteins
ref=(~ups)&(v.notna().sum(axis=1)>=24)
med=v.loc[ref].median(axis=0); v=v-med+med.median();print('median offsets',med.round(3).to_dict())
for k,hi,lo in [('C1',25000,2500),('C2',5000,500),('C3',2500,500)]:
 a=v[[f'LFQ intensity {hi}amol_{i}' for i in (1,2,3)]].to_numpy(); b=v[[f'LFQ intensity {lo}amol_{i}' for i in (1,2,3)]].to_numpy(); na=np.isfinite(a).sum(1);nb=np.isfinite(b).sum(1)
 ok=(na>=2)&(nb>=2);df=na+nb-2; ma=np.nanmean(a,axis=1);mb=np.nanmean(b,axis=1);fc=ma-mb
 ss=np.nansum((a-ma[:,None])**2,axis=1)+np.nansum((b-mb[:,None])**2,axis=1); s2=ss/np.maximum(df,1)
 logvar=np.log(s2[ok & (s2>0)]);dfs=df[ok & (s2>0)];x=logvar-digamma(dfs/2)+np.log(dfs/2)
 vartarget=np.var(x,ddof=1)-np.mean(polygamma(1,dfs/2));print('\n',k,'n-test',sum(ok),'df0target',vartarget)
 d0=brentq(lambda z:float(polygamma(1,z/2))-vartarget,0.001,1e5) if vartarget>0 else 1e5
 log_s0=np.mean(x)+digamma(d0/2)-np.log(d0/2);s0=np.exp(log_s0)
 print('df0, s0',d0,s0**.5,'s2 quantiles',np.quantile(s2[ok],[.1,.5,.9]))
 pval=2*t.sf(abs(fc)/np.sqrt((d0*s0+df*s2)/(d0+df)*(1/np.maximum(na,1)+1/np.maximum(nb,1))),d0+df)
 tested=np.where(ok)[0];ordr=np.argsort(pval[tested]);rank=np.arange(1,len(tested)+1);q=np.empty(len(tested));q[ordr]=np.minimum.accumulate((pval[tested][ordr]*len(tested)/rank)[::-1])[::-1]
 for thr in [.05,.1]:
  sig=ok.copy();sig[ok]=q<thr
  print('FDR',thr,'UPS and other',sum(sig&ups),sum(sig&~ups),'UPS FC med',np.nanmedian(fc[sig&ups]))
  print('test positive fc>0.8',sum(sig&ups&(fc>.8)),sum(sig&~ups&(fc>.8)))
 for tna,tnb in [(3,0),(3,1),(2,0)]:
  sel=(na==tna)&(nb==tnb)
  print('presence',tna,tnb,'UPS/other',sum(sel&ups),sum(sel&~ups),'median high (UPS/other)',np.nanmedian(ma[sel&ups]),np.nanmedian(ma[sel&~ups]))
  for other in ([2500] if k=='C2' else [5000] if k=='C3' else []):
   ac=v[[f'LFQ intensity {other}amol_{i}' for i in (1,2,3)]].notna().sum(axis=1).to_numpy()
   print(' corroboration',other,'3/3 UPS/other',sum(sel&ups&(ac==3)),sum(sel&~ups&(ac==3)))
