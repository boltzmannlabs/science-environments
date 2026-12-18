#!/usr/bin/env python3
"""Reproducible analysis of GEO GSE193336; no external expression data."""
import csv, gzip, json, re, sys, platform, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy import stats, special, optimize
from statsmodels.stats.multitest import multipletests
import statsmodels
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MplPath
# Python 3.14 / Matplotlib recursive Path.__deepcopy__ workaround for plot legends.
MplPath.__deepcopy__ = lambda self, memo: MplPath(self.vertices.copy(), None if self.codes is None else self.codes.copy())
import seaborn as sns

O=Path(__file__).resolve().parent
F='GSE193336_GEO_Processed_Data_Raw_Count_Macrophage.csv.gz'
raw=pd.read_csv(O/F)
ids=raw['geneid'].astype(str)
cols=list(raw.columns[1:]); X=raw[cols].to_numpy(dtype=float)
assert ids.is_unique and len(cols)==8 and np.isfinite(X).all() and (X>=0).all()
series=gzip.open(O/'GSE193336_series_matrix.txt.gz','rt').read().splitlines()
mat={}
for line in series:
 if line.startswith('!Sample_'):
  vals=next(csv.reader([line],delimiter='\t'))
  mat.setdefault(vals[0],[]).append(vals[1:])
titles=mat['!Sample_title'][0]; gsm=mat['!Sample_geo_accession'][0]
donor_char=next(v for v in mat['!Sample_characteristics_ch1'] if v[0].startswith('donor:'))
treat_char=next(v for v in mat['!Sample_characteristics_ch1'] if v[0].startswith('treatment:'))
assert cols==titles and len(cols)==len(set(cols))==len(gsm)
meta=[]
for c,t,g,d in zip(cols,treat_char,gsm,donor_char):
 donor=d.split(': ',1)[1]; condition='LPS_treated' if 'LPS' in t else 'unstimulated'
 assert c==donor+('_LPS' if condition=='LPS_treated' else '_unstim')
 meta.append(dict(sample_id=c,donor_id=donor,treatment=condition,included_in_analysis=True,exclusion_reason=''))
md=pd.DataFrame(meta)
layout=(md.groupby(['donor_id','treatment']).size().eq(1).all() and len(md)==8 and md.donor_id.nunique()==4)
assert layout
md.to_csv(O/'sample_metadata_used.csv',index=False)
nonint=int(np.count_nonzero(X!=np.rint(X)))
assert nonint>0
# Annotation matches the Ensembl R96 model explicitly specified by GEO.
symbol={}
with gzip.open(O/'Homo_sapiens.GRCh38.96.gtf.gz','rt') as fh:
 for line in fh:
  if line.startswith('#'):continue
  fields=line.rstrip('\n').split('\t')
  if len(fields)<9 or fields[2]!='gene':continue
  mid=re.search(r'gene_id "([^"]+)"',fields[8]); ms=re.search(r'gene_name "([^"]+)"',fields[8])
  if mid and ms:symbol[mid.group(1)]=ms.group(1)
syms=ids.map(symbol).fillna('')
# DESeq-style median-of-ratios normalization (non-zero genes in every sample).
positive=(X>0).all(axis=1)
gm=np.exp(np.log(X[positive]).mean(axis=1))
factors=np.median(X[positive]/gm[:,None],axis=0);factors=factors/np.exp(np.mean(np.log(factors)))
normalized=X/factors[None,:]
# Low-expression filter fixed before statistical testing; minimum 10 normalized counts in >=4 samples.
keep=(normalized>=10).sum(axis=1)>=4
Y=np.log2(normalized[keep]+0.5)
N=Y.shape[0]
A=Y[:,[0,2,4,6]];B=Y[:,[1,3,5,7]]

def moderated_test(diffs, df):
 """Common inverse-chi-square variance prior; normal errors of log-expression assumed."""
 n=diffs.shape[1]; mean=diffs.mean(axis=1); s2=diffs.var(axis=1,ddof=1)
 s2=np.maximum(s2,1e-12)
 z=np.log(s2)
 extra=max(1e-6,float(np.var(z,ddof=1)-special.polygamma(1,df/2)))
 df0=float(optimize.brentq(lambda v: special.polygamma(1,v/2)-extra,0.05,2e6))
 logs0=float(np.mean(z)-special.digamma(df/2)+np.log(df/2)+special.digamma(df0/2)-np.log(df0/2))
 s0=float(np.exp(logs0)); post=(df0*s0+df*s2)/(df0+df)
 t=mean/np.sqrt(post/n); p=2*stats.t.sf(np.abs(t),df+df0)
 return mean,t,p,df0,s0

# Paired design is exactly donor-specific contrasts, equivalent to treatment + donor fixed effects.
D=B-A
lfc,t,p,df0,s0=moderated_test(D,3)
padj=multipletests(p,method='fdr_bh')[1]
# No-donor sensitivity: same normalized log values and EB variance procedure, two-group pooled residual df=6.
effect=B.mean(axis=1)-A.mean(axis=1)
s2un=((A-A.mean(axis=1,keepdims=True))**2).sum(axis=1)+((B-B.mean(axis=1,keepdims=True))**2).sum(axis=1)
s2un/=6
z=np.log(np.maximum(s2un,1e-12)); extra=max(1e-6,float(np.var(z,ddof=1)-special.polygamma(1,3)))
df0u=float(optimize.brentq(lambda v:special.polygamma(1,v/2)-extra,0.05,2e6))
s0u=float(np.exp(np.mean(z)-special.digamma(3)+np.log(3)+special.digamma(df0u/2)-np.log(df0u/2)))
post=(df0u*s0u+6*s2un)/(df0u+6)
tu=effect/np.sqrt(post*(1/4+1/4)); pu=2*stats.t.sf(np.abs(tu),6+df0u)
padju=multipletests(pu,method='fdr_bh')[1]
res=pd.DataFrame(dict(gene_id=ids[keep].values,gene_symbol=syms[keep].values,log2_fold_change=lfc,p_value=p,adj_p_value=padj,direction=np.where(lfc>0,'up','down'),significant=padj<0.05))
res.to_csv(O/'deg_results.csv',index=False)

# PCA of 2,000 most variable filtered normalized log2 expression profiles; column-center per gene.
variance=Y.var(axis=1,ddof=1); sel=np.argsort(-variance,kind='stable')[:min(2000,N)]
Z=(Y[sel]-Y[sel].mean(axis=1,keepdims=True)).T
u,s,v=np.linalg.svd(Z,full_matrices=False); pcs=u[:,:3]*s[:3]
# Arbitrary PCA axis signs: orient PC1 toward higher LPS mean for reproducibility.
if pcs[md.treatment.eq('LPS_treated').to_numpy(),0].mean()<pcs[md.treatment.eq('unstimulated').to_numpy(),0].mean():pcs[:,0]*=-1
expl=s*s/(s*s).sum()
coords=md[['sample_id','donor_id','treatment']].copy()
for k in range(3):coords[f'PC{k+1}']=pcs[:,k]
coords.to_csv(O/'pca_coordinates.csv',index=False)

# MSigDB Hallmark: competitive two-sided Wilcoxon rank-sum on gene-wise moderated t.
# A duplicated symbol is collapsed to the gene with largest absolute t, deterministic tie ordering.
ranks=pd.DataFrame({'symbol':syms[keep].values,'t':t,'id':ids[keep].values})
ranks=ranks[ranks.symbol.ne('')].assign(abst=lambda f:f.t.abs()).sort_values(['abst','id'],ascending=[False,True]).drop_duplicates('symbol')
rank_by_symbol=ranks.set_index('symbol').t
hall=[]
for line in (O/'h.all.v2025.1.Hs.symbols.gmt').read_text().splitlines():
 name,link,*members=line.strip().split('\t'); hit=rank_by_symbol.index.isin(set(members))
 n=int(hit.sum()); m=len(hit)-n
 if n<5 or m<5:continue
 # MWU for direction and signed rank-biserial effect (not classical GSEA NES).
 U,pp=stats.mannwhitneyu(rank_by_symbol.to_numpy()[hit],rank_by_symbol.to_numpy()[~hit],alternative='two-sided',method='asymptotic')
 score=2*U/(n*m)-1
 hall.append(dict(pathway=name,collection='MSigDB Hallmark 2025.1.Hs',gene_set_size=n,nes=score,p_value=pp,direction='enriched' if score>0 else 'depleted'))
path=pd.DataFrame(hall);path['adj_p_value']=multipletests(path.p_value,method='fdr_bh')[1]
path=path[['pathway','collection','gene_set_size','nes','p_value','adj_p_value','direction']].sort_values('adj_p_value')
path.to_csv(O/'gsea_pathways.csv',index=False)

TARGETS={'HIF1A':'ENSG00000100644','SLC2A3':'ENSG00000059804','SLC2A6':'ENSG00000160326','ACOD1':'ENSG00000102794','NCF1':'ENSG00000158517','NCF2':'ENSG00000116701','NCF4':'ENSG00000100365','SIRT1':'ENSG00000096717'}
lookup=res.set_index('gene_id');present=set(ids)
target=[]
for name,gid in TARGETS.items():
 if gid in lookup.index:
  v=lookup.loc[gid].to_dict();v['gene_id']=gid;v['gene_symbol']=name;v['status']='tested'
 else:
  v=dict(gene_id=gid,gene_symbol=name,log2_fold_change=None,p_value=None,adj_p_value=None,direction=None,significant=None,status='filtered_out' if gid in present else 'not_detected')
 target.append(v)
targetdf=pd.DataFrame(target)[['gene_id','gene_symbol','log2_fold_change','p_value','adj_p_value','direction','significant','status']]
targetdf.to_csv(O/'target_gene_results.csv',index=False)

fig,ax=plt.subplots(figsize=(8,6))
colors={'unstimulated':'#2563ad','LPS_treated':'#d64a35'}
for donor in md.donor_id.unique():
 ix=np.flatnonzero(md.donor_id.eq(donor).to_numpy());ax.plot(pcs[ix,0],pcs[ix,1],color='#999999',zorder=1,alpha=.7)
for i,row in md.iterrows():
 ax.scatter(pcs[i,0],pcs[i,1],color=colors[row.treatment],marker='o' if row.treatment=='unstimulated' else '^',s=110,zorder=2)
 ax.annotate(row.donor_id,(pcs[i,0],pcs[i,1]),xytext=(6,6),textcoords='offset points',fontsize=9)
ax.set(xlabel=f'PC1 ({expl[0]:.1%} variance)',ylabel=f'PC2 ({expl[1]:.1%} variance)',title='GSE193336: paired donor PCA (line joins donor pair)')
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([],[],color=c,marker=m,linestyle='None',label=l) for l,c,m in [('unstimulated',colors['unstimulated'],'o'),('LPS_treated',colors['LPS_treated'],'^')]])
fig.tight_layout();fig.savefig(O/'qc_pca_plot.png',dpi=170);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,8));sns.heatmap(np.corrcoef(Y.T),vmin=.7,vmax=1,cmap='viridis',square=True,annot=True,fmt='.2f',xticklabels=cols,yticklabels=cols,ax=ax);fig.tight_layout();fig.savefig(O/'sample_correlation.png',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,6));sig=padj<.05;ax.scatter(lfc[~sig],-np.log10(np.maximum(padj[~sig],1e-300)),s=4,alpha=.25,c='#9da3a9');ax.scatter(lfc[sig],-np.log10(np.maximum(padj[sig],1e-300)),s=5,alpha=.45,c=np.where(lfc[sig]>0,'#c64734','#3169af'));ax.axhline(-np.log10(.05),ls='--',color='k',lw=.8);ax.set(xlabel='log2 fold change (LPS / unstimulated)',ylabel='−log10(BH adjusted p)',title='GSE193336: paired donor differential expression');fig.tight_layout();fig.savefig(O/'volcano_plot.png',dpi=160);plt.close(fig)

sep1=abs(pcs[md.treatment.eq('LPS_treated'),0].mean()-pcs[md.treatment.eq('unstimulated'),0].mean())
within1=np.sqrt(np.mean([(pcs[i,0]-pcs[j,0])**2 for i,j in [(0,2),(0,4),(0,6),(1,3),(1,5),(1,7)]]))
pca_sentence=('Treatments separate primarily along PC1' if sep1>within1 else 'Treatment groups do not cleanly separate on PC1')+'; donor-pair connections show within-donor displacement and donor variability.'
sigres=res[res.significant]
summary={
 'samples_input':len(cols),'samples_retained':len(cols),'donors_used':md.donor_id.unique().tolist(),
 'data_used':{'expression_file':F,'metadata_file':'GSE193336_series_matrix.txt.gz','annotation_file':'Homo_sapiens.GRCh38.96.gtf.gz','gene_sets_file':'h.all.v2025.1.Hs.symbols.gmt','data_type':'non-integer gene-level estimated counts, GEO-described as raw counts'},
 'data_checks':{'data_type_found':'non-integer estimated gene-level counts (GEO raw-count labeled, fractional values observed)','values_are_integers':False,'sample_layout_matches_design':bool(layout),'handling':'Do not round; use median-ratio normalization and paired empirical-Bayes moderated t tests on log2(normalized counts + 0.5); count likelihood not used.'},
 'genes_tested':len(res),'significance_criteria':{'adj_p_value':'BH FDR < 0.05','absolute_log2_fold_change':'none'},
 'significant_genes':int(sig.sum()),'upregulated_genes':int((sig&(lfc>0)).sum()),'downregulated_genes':int((sig&(lfc<0)).sum()),
 'top_induced_genes':sigres.sort_values('log2_fold_change',ascending=False).gene_id.head(20).tolist(),
 'top_repressed_genes':sigres.sort_values('log2_fold_change').gene_id.head(20).tolist(),
 'target_gene_results':json.loads(targetdf.to_json(orient='records')),
 'pca':{'transformation':'log2(median-ratio normalized estimated counts + 0.5); each selected gene centered across samples','genes_used':f'Top {len(sel)} most variable genes from {N} prefiltered genes, variance on transformed data','variance_explained_PC1':float(expl[0]),'variance_explained_PC2':float(expl[1]),'separation':pca_sentence},
 'pathway_analysis':{'method':'competitive two-sided Mann–Whitney U of moderated t scores for member genes versus all nonmember genes; signed rank-biserial effect in nes column (not a classical GSEA NES); BH within tested sets','collections':['MSigDB Hallmark 2025.1.Hs'],'ranking_or_test_statistic':'paired donor empirical-Bayes moderated t (LPS minus unstimulated); collapse duplicate symbols by largest |t|','gene_sets_tested':len(path)},
 'model':{'statistical_method':'paired donor difference on log2 normalized estimated counts; empirical-Bayes moderated t with shared inverse-chi-square prior estimated from log residual variances; two-sided t null; BH FDR','design_formula':'~ donor_id + treatment; donor-matched LPS minus unstimulated, equivalent to one-sample test on four within-donor differences','residual_df_before_moderation':3,'prior_df':df0,'prior_variance':s0,'normalization':'DESeq-style median of ratios on genes positive in all samples; factors normalized to geometric mean 1','filter':'At least 10 median-ratio normalized counts in at least 4/8 samples (applied identically to both model comparisons)','fold_change':'mean across four donor-specific differences in log2(normalized estimated counts + 0.5); pseudocount dependent at low counts'},
 'pairing_effect':{'significant_with_donor_term':int(sig.sum()),'significant_without_donor_term':int((padju<.05).sum()),'statement':f'Including donor pairing changed the BH-significant count from {int((padju<.05).sum())} (unpaired pooled-variance model) to {int(sig.sum())} (paired model) on the same filtered genes; neither comparison tests individual donors as replicates.'},
 'software_used':{'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__,'scipy':scipy.__version__,'statsmodels':statsmodels.__version__,'matplotlib':matplotlib.__version__,'seaborn':sns.__version__,'packages_installed_during_analysis':'none'},
 'limitations':['Only four independent donors; residual degrees of freedom are three before moderation and population inference is uncertain.','The GEO-named raw count matrix contains fractional counts; source read-assignment/estimation details cannot be fully reconstructed, so a count negative-binomial model was not imposed.','Log-pseudocount fold changes and log-normal moderated t approximation depend on normalization and low-count filtering; no gene-specific observational weights or quantification uncertainty available.','Hallmark competitive rank-sum does not model gene-gene correlation or provide classical GSEA normalized enrichment scores; gene-set p-values may be optimistic.','PCA is descriptive and not proof of statistical separation.','One LPS concentration and 24-hour timepoint; mRNA does not establish protein activity, metabolic flux, or causality.','Gene symbols mapped from Ensembl release 96, while Hallmark membership uses 2025.1.Hs symbols; naming updates may reduce overlap.']}
(O/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
print(json.dumps({'genes_tested':N,'significant':int(sig.sum()),'up':summary['upregulated_genes'],'down':summary['downregulated_genes'],'unpaired':summary['pairing_effect']['significant_without_donor_term'],'prior_df':df0,'pca_variance':expl[:3].tolist(),'symbols_mapped':int(syms.ne('').sum()),'unmapped_all':int(syms.eq('').sum()),'hallmark_sets':len(path),'target':targetdf.to_dict('records'),'top_pathways':path.head(15).to_dict('records')},indent=2))
