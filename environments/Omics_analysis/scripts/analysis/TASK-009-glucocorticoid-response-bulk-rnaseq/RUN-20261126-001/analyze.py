"""Reproducible paired, empirical-Bayes analysis of GSE109439 MMSEQ log_mu."""
import gzip, csv, json, re, sys, platform, warnings, requests
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy import stats, optimize, special
from statsmodels.stats.multitest import multipletests
from sklearn.decomposition import PCA
import sklearn, statsmodels, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.path as mpath
# Work around a Path.__deepcopy__ recursion in this Python 3.14/Matplotlib build.
mpath.Path.__deepcopy__=lambda self,memo: mpath.Path(self.vertices.copy(),None if self.codes is None else self.codes.copy())
import seaborn as sns

OUT=Path(__file__).resolve().parent
LOG=[]
def log(s):
    print(s,flush=True); LOG.append(str(s))

with gzip.open(OUT/'GSE109439_series_matrix.txt.gz','rt') as f:
    mat=f.read()
lines={}
for line in mat.splitlines():
    if line.startswith('!Sample_'):
        k,*values=next(csv.reader([line],delimiter='\t'))
        lines.setdefault(k,[]).append(values)
samples=lines['!Sample_geo_accession'][0]
titles=lines['!Sample_title'][0]
ctypes=[r for r in lines['!Sample_characteristics_ch1'] if r[0].startswith('cell type:')][0]
donors=[r for r in lines['!Sample_characteristics_ch1'] if r[0].startswith('donor:')][0]
descriptions=lines['!Sample_description'][0]
files=sorted(OUT.glob('GSM*.gene.mmseq.txt.gz'))
assert len(samples)==len(files)==16
metadata=[]
for gsm,title,ct,don,desc in zip(samples,titles,ctypes,donors,descriptions):
    match=[f for f in files if f.name.startswith(gsm+'_')]
    assert len(match)==1 and re.fullmatch(r'Donor[1-4]_RNA_(Monocyte|Macrophage)_(Veh|TA)',title), (gsm,title)
    tg=title.split('_'); fname=match[0].name
    assert ('_Mo_' if tg[2]=='Monocyte' else '_Mf_') in fname
    assert ('_Veh_' if tg[3]=='Veh' else '_TA_') in fname
    assert f'Donor{tg[0][-1]}' in fname
    assert ct=='cell type: '+('Monocytes' if tg[2]=='Monocyte' else 'Macrophages')
    assert don.startswith('donor: Buffycoat ')
    assert ('TA for 4 hours' in desc) == (tg[3]=='TA')
    metadata.append(dict(sample_id=gsm,donor_id=don.split(': ',1)[1],cell_type='Primary monocyte' if tg[2]=='Monocyte' else 'Monocyte-derived macrophage',treatment='TA-treated' if tg[3]=='TA' else 'Vehicle',included_in_analysis=True,exclusion_reason='',title=title,filename=fname, donor_number=tg[0]))
meta=pd.DataFrame(metadata)
assert meta.groupby(['donor_id','cell_type','treatment']).size().eq(1).all() and len(meta.groupby(['donor_id','cell_type','treatment']))==16
log('Verified 16 sample identities against GEO series matrix, descriptions, filename and donor labels; 4 complete paired donors: '+str(meta[['donor_number','donor_id']].drop_duplicates().values.tolist()))
log('Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109439 ; matrix https://ftp.ncbi.nlm.nih.gov/geo/series/GSE109nnn/GSE109439/matrix/GSE109439_series_matrix.txt.gz ; expression files from series supplementary filelist.')
log('GEO metadata reports MMSEQ-inferred expression; actual columns log_mu, sd, mcse, iact, effective_length, unique_hits, ntranscripts, observed, percentiles. log_mu is continuous log expression, not counts.')

all_expr=[];all_hits=[];qc=[];ids=None
for row in meta.itertuples():
    with gzip.open(OUT/row.filename,'rt') as f:
        mapped=int(f.readline().strip().split(':')[1])
    df=pd.read_csv(OUT/row.filename,sep='\t',comment='#',usecols=['feature_id','log_mu','unique_hits','observed'])
    if ids is None: ids=df['feature_id'].astype(str).to_numpy()
    else: assert np.array_equal(ids,df['feature_id'].astype(str).to_numpy()),'gene order / IDs differ in '+row.filename
    assert df.feature_id.is_unique
    x=df.log_mu.to_numpy(float);h=df.unique_hits.to_numpy(float)
    assert np.isfinite(x).all() and np.isfinite(h).all() and (h>=0).all()
    all_expr.append(x);all_hits.append(h)
    qc.append(dict(sample_id=row.sample_id,donor_id=row.donor_id,cell_type=row.cell_type,treatment=row.treatment,
       mapped_fragments=mapped,sum_unique_hits=int(h.sum()),genes_unique_hits_ge_10=int((h>=10).sum()),
       genes_observed=int((df.observed==1).sum()),median_log_mu_observed=float(np.median(x[df.observed==1]))))
X=np.stack(all_expr,axis=1); H=np.stack(all_hits,axis=1)
q=pd.DataFrame(qc)
log(f'Input: {len(ids)} Ensembl gene IDs x {len(meta)} samples; all samples have finite log_mu, nonnegative integer unique_hits.')
log('Mapped fragments by sample: '+str(dict(zip(meta.sample_id,q.mapped_fragments))))
log('Genes with >=10 unique hits per sample range: '+str((q.genes_unique_hits_ge_10.min(),q.genes_unique_hits_ge_10.max())))

# Data-dependent robust location normalization (only well-observed genes across most samples).
anchor=(H>=10).sum(axis=1)>=12
assert anchor.sum()>2000
anchor_expr=X[anchor]
ref=np.median(anchor_expr,axis=1)
offsets=np.median(anchor_expr-ref[:,None],axis=0)
offsets-=np.median(offsets)
X=X-offsets[None,:]
q['log_mu_location_offset_subtracted']=offsets
q.to_csv(OUT/'sample_qc.csv',index=False)
meta[['sample_id','donor_id','cell_type','treatment','included_in_analysis','exclusion_reason']].to_csv(OUT/'sample_metadata_used.csv',index=False)
log('Location offsets (natural log units) '+str(dict(zip(meta.sample_id,np.round(offsets,4)))))
log(f'Median-centering anchors: {anchor.sum()} genes with >=10 unique hits in >=12/16 samples; per-sample median across genes of (log_mu - gene median) subtracted.')

# BH-FDR 0.05 plus observed |log2FC|>=1; finite pairwise data, four donors.
def analyze(ctype):
    sub=meta[meta.cell_type==ctype]
    veh=sub[sub.treatment=='Vehicle'].set_index('donor_id').loc[sub.donor_id.drop_duplicates()]
    ta=sub[sub.treatment=='TA-treated'].set_index('donor_id').loc[veh.index]
    iv=[meta.index[meta.sample_id==v][0] for v in veh.sample_id]
    it=[meta.index[meta.sample_id==t][0] for t in ta.sample_id]
    allidx=iv+it
    # no sample excluded; gene-independent expression evidence filter, including condition-specific expression
    eligible=(H[:,allidx]>=10).sum(axis=1)>=4
    log(f'{ctype}: {int(eligible.sum())} / {len(ids)} genes passed >=10 unique hits in >=4 of 8 samples (4 complete pairs).')
    diff=(X[eligible][:,it]-X[eligible][:,iv])/np.log(2) # one paired contrast per donor
    n=diff.shape[1]; dof=n-1
    lfc=np.mean(diff,axis=1)
    v=np.var(diff,axis=1,ddof=1)
    # Classic limma-style empirical Bayes variance moderation on donor-difference residuals.
    # Null prior: df0*s0^2 / chi-square(df0); match mean/variance of log sample variances.
    usable=np.isfinite(v)&(v>1e-10)
    lv=np.log(v[usable])
    v_emp=float(np.var(lv,ddof=1)); base=float(special.polygamma(1,dof/2))
    target=max(v_emp-base,0)
    if target<=0:
        df0=1000.0; log(f'{ctype}: estimated log variance below sampling floor; capped prior df at 1000')
    else:
        df0=float(optimize.brentq(lambda d:special.polygamma(1,d/2)-target,0.05,1000.0)) if target>special.polygamma(1,500) else 1000.0
    log_s0=float(np.mean(lv)-special.digamma(dof/2)+np.log(dof/2)+special.digamma(df0/2)-np.log(df0/2))
    s0=np.exp(log_s0)
    vp=(df0*s0+dof*v)/(df0+dof)
    t=lfc/np.sqrt(vp/n)
    p=np.asarray(2*stats.t.sf(np.abs(t),dof+df0))
    p=np.clip(p,np.finfo(float).tiny,1)
    padj=multipletests(p,method='fdr_bh')[1]
    sig=(padj<0.05)&(np.abs(lfc)>=1)
    direction=np.where(lfc>0,'up',np.where(lfc<0,'down','unchanged'))
    df=pd.DataFrame(dict(gene_id=ids[eligible],gene_symbol='',log2_fold_change=lfc,p_value=p,adj_p_value=padj,direction=direction,significant=sig))
    df=df.sort_values(['adj_p_value','p_value','gene_id'],kind='stable')
    log(f'{ctype}: prior residual df={df0:.3f}, s0^2={s0:.5f}, residual df={dof}; significant={int(sig.sum())} up={int((sig&(lfc>0)).sum())} down={int((sig&(lfc<0)).sum())}')
    return df,dict(df0=df0,s0_squared=s0,genes_tested=int(eligible.sum()),significant=int(sig.sum()),up=int((sig&(lfc>0)).sum()),down=int((sig&(lfc<0)).sum()),n_pairs=n)

mono,ms=analyze('Primary monocyte');mac,fs=analyze('Monocyte-derived macrophage')
mono.to_csv(OUT/'monocyte_DE_results.csv',index=False)
mac.to_csv(OUT/'macrophage_DE_results.csv',index=False)
M=mono.set_index('gene_id');F=mac.set_index('gene_id')
union=pd.Index(ids[np.isin(ids,mono.gene_id)|np.isin(ids,mac.gene_id)],name='gene_id')
comp=pd.DataFrame(index=union)
comp['gene_symbol']=''
for label,df in [('monocytes',M),('macrophages',F)]:
    comp[f'log2_fold_change_{label}']=df.log2_fold_change.reindex(union)
    comp[f'adj_p_value_{label}']=df.adj_p_value.reindex(union)
a=M.significant.reindex(union,fill_value=False).to_numpy(dtype=bool)
b=F.significant.reindex(union,fill_value=False).to_numpy(dtype=bool)
comp['response_category']=np.select([a&b,a&~b,~a&b],['shared','monocyte_only','macrophage_only'],default='neither')
comp.reset_index().to_csv(OUT/'response_comparison.csv',index=False)
category=comp.response_category.value_counts().to_dict();log('Response categories '+str(category))

# QC visuals: common informative genes; correlation across samples, and PCA.
qcgenes=(H>=10).sum(axis=1)>=12
Q=X[qcgenes,:]; C=np.corrcoef(Q.T)
fig,ax=plt.subplots(figsize=(11,9))
labels=[f"{r.sample_id[-4:]} {r.donor_number} {'Mo' if r.cell_type=='Primary monocyte' else 'Mf'} {'TA' if r.treatment=='TA-treated' else 'Veh'}" for r in meta.itertuples()]
im=ax.imshow(C,vmin=0,vmax=1,cmap='viridis',aspect='equal')
# Avoid seaborn's set_ticks path, which recurses on this Python 3.14/Matplotlib build.
ax.tick_params(bottom=False,left=False,labelbottom=False,labelleft=False)
for i,label in enumerate(labels):
    ax.text(i,-0.6,label,rotation=85,va='bottom',ha='center',fontsize=6,clip_on=False)
    ax.text(-0.6,i,label,va='center',ha='right',fontsize=6,clip_on=False)
ax.set_title('Pearson correlation of normalized log_mu',pad=145)
fig.subplots_adjust(left=.27,top=.72,right=.86,bottom=.08)
fig.colorbar(im,ax=ax,fraction=.045);fig.savefig(OUT/'sample_correlation.png',dpi=170);plt.close(fig)
Z=(Q-Q.mean(axis=1,keepdims=True)).T
P=PCA(n_components=2).fit(Z); pc=P.transform(Z)
fig,ax=plt.subplots(figsize=(12,8))
for ctype,color in [('Primary monocyte','tab:blue'),('Monocyte-derived macrophage','tab:orange')]:
    for trt,marker in [('Vehicle','o'),('TA-treated','^')]:
        mask=(meta.cell_type==ctype)&(meta.treatment==trt)
        ax.scatter(pc[mask,0],pc[mask,1],color=color,marker=marker,s=110,edgecolors='black',label=f'{ctype}, {trt}')
for i,r in enumerate(meta.itertuples()):ax.annotate(r.donor_number,pc[i],fontsize=8,xytext=(4,4),textcoords='offset points')
ax.set_xlabel(f'PC1 ({P.explained_variance_ratio_[0]*100:.1f}%)');ax.set_ylabel(f'PC2 ({P.explained_variance_ratio_[1]*100:.1f}%)')
ax.set_title('Samples: color=cell type, marker=treatment, label=donor');ax.legend(loc='best',fontsize=8);fig.tight_layout();fig.savefig(OUT/'pca_samples.png',dpi=180);plt.close(fig)

def volcano(df,name):
    fig,ax=plt.subplots(figsize=(9,6))
    p=np.maximum(df.p_value.to_numpy(),1e-300)
    ax.scatter(df.log2_fold_change,-np.log10(p),c=np.where(df.significant,np.where(df.log2_fold_change>0,'firebrick','steelblue'),'lightgray'),s=5,alpha=.5,rasterized=True)
    ax.axvline(-1,c='gray',ls='--');ax.axvline(1,c='gray',ls='--')
    ax.set(xlabel='log2(TA / vehicle), donor-paired',ylabel='-log10(raw p)',title=name+'; colored if BH FDR < 0.05 and |log2FC| >= 1')
    fig.tight_layout();fig.savefig(OUT/f'volcano_{name}.png',dpi=180);plt.close(fig)
volcano(mono,'monocytes');volcano(mac,'macrophages')

summary={
 'samples_input':int(len(meta)),'samples_retained':int(meta.included_in_analysis.sum()),
 'donors_used':meta.donor_id.drop_duplicates().tolist(),
 'genes_tested':{'monocytes':ms['genes_tested'],'macrophages':fs['genes_tested']},
 'significance_criteria':{'adj_p_value':'< 0.05 (Benjamini-Hochberg, per cell type)','abs_log2_fold_change':'>= 1 (observed effect-size filter after test)'},
 'significant_genes_monocytes':ms['significant'],'significant_genes_macrophages':fs['significant'],
 'upregulated_genes_monocytes':ms['up'],'downregulated_genes_monocytes':ms['down'],
 'upregulated_genes_macrophages':fs['up'],'downregulated_genes_macrophages':fs['down'],
 'shared_significant_genes':int(category.get('shared',0)),
 'monocyte_only_significant_genes':int(category.get('monocyte_only',0)),
 'macrophage_only_significant_genes':int(category.get('macrophage_only',0)),
 'model':'Per-cell-type donor-paired TA minus vehicle contrasts of MMSEQ natural-log expression (log_mu), median-location normalized; four paired donor differences per gene, log2 FC=mean paired difference / ln(2); empirical-Bayes moderated two-sided t test with residual df=3 and estimated shared scaled-inverse-chi-square variance prior; BH FDR per cell type; significant if adjusted p<0.05 and |observed log2FC|>=1.',
 'software_used':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':scipy.__version__,'statsmodels':statsmodels.__version__,'scikit-learn':sklearn.__version__,'matplotlib':matplotlib.__version__,'seaborn':sns.__version__,'requests':requests.__version__,'GEOquery':'not used; GEO files downloaded via Python requests (see download_geo.py)'},
 'limitations':['Only four donors and one sample per donor per condition and cell type; gene-wise uncertainty remains high.',
 'MMSEQ log_mu represents inferred log expression (not raw or estimated fragment counts); count-based NB models and voom count weights are inappropriate without original counts.',
 'No gene-symbol mapping exists in the supplied GEO MMSEQ files or sequencing-platform annotation; gene_symbol left empty for Ensembl IDs rather than sourcing an annotation dataset beyond the specified accession.',
 'MMSEQ per-sample posterior sd values were not propagated into the paired biological variance model.',
 'The significance category shared/only is based on two separate tests and does not constitute a formal cell-type-by-treatment interaction test.',
 'Location normalization assumes most reliably measured genes are not uniformly shifted by TA; violations could alter effects.',
 'The log2FC cutoff is an observed-effect filter after a zero-null p-value, not a test of exceeding a 2-fold true effect.'],
 'data_used':'16 GEO per-sample .gene.mmseq.txt.gz MMSEQ log_mu values (natural logarithm of inferred expression); unique_hits used only to filter well-supported genes, not as counts for DE.',
 'filtering': 'Per cell type: gene tested if >=10 unique_hits in >=4 of 8 samples. All 16 samples retained. No imputation.',
 'variance_prior_estimates':{'monocytes':ms,'macrophages':fs},
 'normalized_expression_offsets':{k:float(v) for k,v in zip(meta.sample_id,offsets)}
}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

# report based only on observed outputs and metadata
report=f'''GLUCOCORTICOID RESPONSE IN HUMAN MONOCYTES AND MACROPHAGES — GSE109439

Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE109439
Data: GEO series matrix and all 16 GSM*.gene.mmseq.txt.gz supplementary files (download_geo.py); bigWig tracks are signal tracks, not an expression/count matrix, and were not used. GEO's series matrix has sample annotations but no expression table.

Sample identities: 16 samples from four biological donors, four matched samples per donor: primary monocyte vehicle, primary monocyte TA, monocyte-derived macrophage vehicle, macrophage TA. GEO donor names are Buffycoat 9, Buffycoat 12, Buffycoat 27 and Buffycoat 28, corresponding to file/title Donor1–Donor4. Treatment is 1 µM triamcinolone acetonide (TA) for 4 h vs DMSO vehicle (GEO protocol and descriptions). Titles, GEO sample descriptions, cell-type characteristics, donor characteristics and file names were checked for agreement, with exactly one sample in each donor x cell type x treatment cell; see sample_metadata_used.csv. None excluded.

Data type: the MMSEQ gene files each contain {len(ids):,} Ensembl gene IDs and columns feature_id, log_mu, sd, mcse, iact, effective_length, true_length, unique_hits, ntranscripts, observed and percentiles. Values in log_mu are continuous and negative for very-low-expression genes, whereas unique_hits are integer gene-unique hits, NOT a complete gene count assignment. GEO's general "counts per gene" description is insufficient to override the actual log_mu column semantics; neither log_mu nor unique_hits was treated as an NB count matrix. log_mu was interpreted as natural-log inferred expression, consistent with e.g. exp(3.315)=27.5; if its underlying expression unit differs across libraries, fold changes after normalization remain conditional on that unit. Gene symbols were not provided in the specified GEO inputs or platform; the Ensembl identifiers are reported exactly and gene_symbol cells left blank, without importing a separate annotation source.

QC: all {len(meta)} samples have finite log_mu, no duplicate gene IDs and consistent gene order. Mapped fragments range {q.mapped_fragments.min():,}–{q.mapped_fragments.max():,}; genes with >=10 unique hits per sample range {q.genes_unique_hits_ge_10.min():,}–{q.genes_unique_hits_ge_10.max():,}. See sample_qc.csv and sample_correlation.png/pca_samples.png. Without FASTQs, no alignment-level duplication, mapping quality or contamination QC was available. A sample was not dropped merely for a different library size. A gene was tested separately in each cell type if it had >=10 unique_hits in >=4 of 8 samples (including treatment-specific genes); {ms['genes_tested']:,} passed in monocytes and {fs['genes_tested']:,} in macrophages. All failing genes are omitted from the relevant DE table (not silently imputed). A set of {anchor.sum():,} anchors with >=10 unique hits in >=12/16 samples was used for location normalization: subtract from each sample the median of gene-wise differences from each anchor gene's across-sample median. Per-sample offsets appear in sample_qc.csv and summary.json.

Statistics: separately within each cell type, the design is log2(expression) ~ donor (four fixed-effect blocks) + treatment; the TA coefficient equals the mean of four within-donor TA-minus-vehicle differences. The four donor-level differences provide gene-wise residual df=3. To reduce unstable gene-wise variances, a limma-style empirical-Bayes moderated t test shrinks each residual variance toward a common scaled-inverse-chi-square prior, whose df and scale are estimated by matching the first two moments of log residual variances across genes (not a fitted limma package). Prior df values: monocytes {ms['df0']:.2f}, macrophages {fs['df0']:.2f}. Two-sided raw p-values use a t distribution with df=3+prior df; BH FDR calculated separately across all tested genes in each cell type. "Significant" requires FDR<0.05 and observed |log2FC|>=1. This is a practical-size filter following a test of zero effect, not a test that the *true* effect exceeds 2-fold. Positive log2FC means greater expression with TA than vehicle; negative means lower.

Results: {ms['significant']:,} significant monocyte genes ({ms['up']:,} up, {ms['down']:,} down) and {fs['significant']:,} significant macrophage genes ({fs['up']:,} up, {fs['down']:,} down). Shared significant: {category.get('shared',0):,}; monocyte-only: {category.get('monocyte_only',0):,}; macrophage-only: {category.get('macrophage_only',0):,}; neither: {category.get('neither',0):,}. Gene IDs, observed magnitudes, p-values and directions are in the two DE tables; every gene tested in either cell type is in response_comparison.csv, with missing estimates left blank in an untested type. Volcano plots use raw p-values on y and explicitly color significant genes by both FDR and observed size.\n'''
for title,df in [('Monocytes',mono),('Macrophages',mac)]:
    top=df.loc[df.significant].nsmallest(8,'adj_p_value')
    report+=f'Example strongest {title} signals (Ensembl ID : log2FC, FDR): '+('; '.join(f'{r.gene_id}: {r.log2_fold_change:+.2f}, {r.adj_p_value:.2g}' for r in top.itertuples()) or 'none')+'\n'
report+='''\nInterpretation and uncertainty: overlap suggests responses shared by cell types, but a gene significant in one and not in the other is NOT evidence of a statistically different treatment effect. A joint donor-blocked cell-type x treatment interaction test would be needed for that claim, and is not performed here. Four donors limit power and make outlier effects substantial; the fitted common variance prior assumes approximate exchangeability of genes after filtering. MMSEQ inferential uncertainty (per-sample sd) is not included, which may overstate precision for some ambiguous genes. Pairing removes stable donor baseline variation but not donor-specific treatment effects, differentiation-related variability or batch effects. No external gene annotation or pathway analysis was performed. No raw-count-based DESeq2/edgeR tests or limma-voom analysis were performed because the available input does not provide a validated integer/estimated count matrix for those workflows.\n'''
report+='\nExecution details and warnings: see run_log.txt. Script: analyze.py.\n'
(OUT/'Analysis report.txt').write_text(report)
log('Wrote tables, plots, report, summary. Top signals:')
for name,df in [('monocytes',mono),('macrophages',mac)]:
    log(name+' '+df.loc[df.significant,['gene_id','log2_fold_change','adj_p_value']].head(5).to_string(index=False))
(OUT/'run_log.txt').write_text('Commands: python download_geo.py; python analyze.py (initial attempts failed while drawing figures); python analyze.py (final successful run).\n'+ '\n'.join(LOG)+'\nWarnings/errors: initial analysis attempts raised RecursionError in Matplotlib Path.__deepcopy__ while rendering the sample-correlation figure; fixed in analyze.py with a Path-copy workaround. Final run emitted MatplotlibDeprecationWarning for float x/y Path parameters during image rendering; plots and outputs were saved successfully. No DE model convergence errors reported.\n')
