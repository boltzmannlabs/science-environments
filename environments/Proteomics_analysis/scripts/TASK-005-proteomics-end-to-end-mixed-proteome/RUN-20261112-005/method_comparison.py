# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005")))

import numpy as np, pandas as pd
from scipy import special, optimize, stats
from statsmodels.stats.multitest import multipletests
p=str(_PROTEOMICS_INPUT)
d=pd.read_csv(p,sep='\t',low_memory=False)
d=d[d[['Reverse','Contaminant','Only identified by site']].isna().all(axis=1)].copy()
sp=d['Fasta headers'].fillna('').str.extract(r'_([A-Z]+)\b')[0]
for prefix in ('Intensity','LFQ intensity'):
 cols=[f'{prefix} {v}' for v in ('H1','H2','H3','L1','L2','L3')]
 x=np.log2(d[cols].astype(float).replace(0,np.nan));human=sp.eq('HUMAN')
 complete=x.notna().all(axis=1)
 anchor=x.loc[human & complete].median(axis=0)
 y=x-anchor
 center=np.median(y.loc[human&complete,cols[:3]].mean(axis=1)-y.loc[human&complete,cols[3:]].mean(axis=1))
 y.loc[:,cols[:3]]=y.loc[:,cols[:3]]-center
 n1=y[cols[:3]].notna().sum(axis=1);n0=y[cols[3:]].notna().sum(axis=1)
 ok=(n1>=2)&(n0>=2)
 z=y.loc[ok]; nh=n1.loc[ok];nl=n0.loc[ok]
 fc=z[cols[:3]].mean(axis=1)-z[cols[3:]].mean(axis=1)
 sse=(z[cols[:3]].sub(z[cols[:3]].mean(axis=1),axis=0)**2).sum(axis=1)+(z[cols[3:]].sub(z[cols[3:]].mean(axis=1),axis=0)**2).sum(axis=1)
 df=(nh+nl-2).to_numpy();v=(sse/df).to_numpy(); baseline=v[df==4];lv=np.log(baseline)
 # var(log s^2) = trigamma(df/2)+trigamma(df0/2), for fixed df=4
 excess=max(np.var(lv,ddof=1)-special.polygamma(1,2),0.003)
 df0=2*optimize.brentq(lambda a:special.polygamma(1,a)-excess,0.01,10000)
 s0=np.exp(np.mean(lv)-special.digamma(2)+np.log(2)+special.digamma(df0/2)-np.log(df0/2))
 post=(df0*s0+df*v)/(df0+df)
 t=fc.to_numpy()/np.sqrt(post*(1/nh.to_numpy()+1/nl.to_numpy()))
 pv=2*stats.t.sf(np.abs(t),df0+df);q=multipletests(pv,method='fdr_bh')[1]
 print('\n',prefix,'tested',int(ok.sum()),'center',center,'prior df',df0,'s0',s0)
 for name,m in [('human',sp.loc[ok].eq('HUMAN').to_numpy()),('coli',sp.loc[ok].eq('ECOLI').to_numpy())]:
  print(name,'n',m.sum(),'calls',sum((q<.05)&m),'fc median',np.median(fc.to_numpy()[m]),'signif fc median',np.median(fc.to_numpy()[m&(q<.05)]),'at .01',sum((q<.01)&m))
 print('sig overall',sum(q<.05),'n not complete',sum(ok&~complete))
 for cutoff in [0.5,0.75,1.,1.25]:
  hit=(q<.05)&(np.abs(fc.to_numpy())>=cutoff)
  print('cutoff',cutoff,'calls',int(hit.sum()),'human',int((hit&sp.loc[ok].eq('HUMAN').to_numpy()).sum()),'coli',int((hit&sp.loc[ok].eq('ECOLI').to_numpy()).sum()))
