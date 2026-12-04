"""Reproducible analysis of GEO GSE96583 batch 2; uses only downloaded GEO files."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
os.environ['MPLBACKEND']='Agg'
import gzip, json, warnings, importlib.metadata as pkg
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.io import mmread
from scipy import sparse
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
from pydeseq2.default_inference import DefaultInference
import matplotlib.pyplot as plt

root=Path(__file__).parent; input_dir=root/'input'; out=root/'output'; out.mkdir(exist_ok=True)
features=pd.read_csv(input_dir/'GSE96583_batch2.genes.tsv.gz',sep='\t',header=None,names=['id','symbol'],keep_default_na=False)
meta=pd.read_csv(input_dir/'GSE96583_batch2.total.tsne.df.tsv.gz',sep='\t',index_col=0)
assert features.shape[0]==35635 and meta.index.is_unique
symbols=features.symbol.to_numpy()
unique_symbols, gene_indices=np.unique(symbols,return_inverse=True)
aggregation=sparse.csr_matrix((np.ones(len(symbols),dtype=np.int8),(np.arange(len(symbols)),gene_indices)),shape=(len(symbols),len(unique_symbols)))
mt_mask=np.char.startswith(symbols.astype(str),'MT-')
records=[]; pseudobulk={}; qc=[]; discrepancies=[]
for accession,suffix,condition in [('GSM2560248','2.1','ctrl'),('GSM2560249','2.2','stim')]:
    with gzip.open(input_dir/f'{accession}_{suffix}.mtx.gz','rb') as h:
        x=mmread(h).T.tocsr().astype(np.int32)
    barcodes=pd.read_csv(input_dir/f'{accession}_barcodes.tsv.gz',sep='\t',header=None,keep_default_na=False)[0]
    assert len(barcodes)==x.shape[0] and x.shape[1]==len(features)
    m=meta.loc[barcodes.to_numpy()].copy()
    assert m.index.equals(pd.Index(barcodes))
    errors=int((m.stim!=condition).sum()); discrepancies.append((accession,errors))
    print('well',accession,condition,x.shape,'metadata-condition mismatches',errors,flush=True)
    m['condition']=condition # GEO well identity, not discordant per-cell stim labels
    m['donor']=m.ind.astype(str)
    m['n_umi']=np.asarray(x.sum(axis=1)).ravel()
    m['n_gene']=np.diff(x.indptr)
    m['pct_mt']=100*np.asarray(x[:,mt_mask].sum(axis=1)).ravel()/np.maximum(m.n_umi.to_numpy(),1)
    m['pass_qc']=(m.multiplets=='singlet')&(m.n_gene>=200)&(m.pct_mt<=20)
    for (donor,cell), indices in m.loc[m.pass_qc].groupby(['donor','cell'],dropna=False).indices.items():
        # groupby indices are offsets into pass-QC subset
        filtered=np.flatnonzero(m.pass_qc.to_numpy())
        rows=filtered[indices]
        if pd.isna(cell): continue
        pseudobulk[(str(donor),condition,str(cell))]=np.asarray(x[rows].sum(axis=0)).ravel().astype(np.int64)
    for donor, indices in m.loc[m.pass_qc].groupby('donor').indices.items():
        rows=np.flatnonzero(m.pass_qc.to_numpy())[indices]
        pseudobulk[(str(donor),condition,'all_cells')]=np.asarray(x[rows].sum(axis=0)).ravel().astype(np.int64)
    for (donor,cell), n in m.loc[m.pass_qc].groupby(['donor','cell'],dropna=False).size().items():
        records.append({'donor':str(donor),'condition':condition,'cell_type':str(cell),'cells':int(n)})
    qc.append(m.assign(accession=accession)[['accession','condition','donor','cell','multiplets','n_umi','n_gene','pct_mt','pass_qc']])
    del x
qc=pd.concat(qc); samples=pd.DataFrame(records)
samples.to_csv(out/'sample_qc.csv',index=False)
qc.groupby(['condition','multiplets','pass_qc']).size().rename('cells').to_csv(out/'qc_counts.csv')
print('QC groups',qc.groupby(['condition','multiplets','pass_qc']).size().to_string(),flush=True)
print('cell counts\n',samples.pivot_table(index=['donor','condition'],columns='cell_type',values='cells',fill_value=0).to_string(),flush=True)

celltypes=['all_cells']+sorted(x for x in samples.cell_type.unique() if x not in ('nan','all_cells'))
results=[]; tested=[]; inferred={}; inference=DefaultInference(n_cpus=4)
for cell in celltypes:
    available=[]
    for donor in sorted(qc.donor.unique()):
        a=samples.loc[(samples.donor==donor)&(samples.condition=='ctrl')&(samples.cell_type==cell),'cells']
        b=samples.loc[(samples.donor==donor)&(samples.condition=='stim')&(samples.cell_type==cell),'cells']
        if cell=='all_cells' or (len(a) and len(b) and a.iloc[0]>=10 and b.iloc[0]>=10): available.append(donor)
    if len(available)<5:
        print('SKIP',cell,'only',len(available),'adequate donor pairs',flush=True);continue
    keys=[(donor,condition,cell) for donor in available for condition in ('ctrl','stim')]
    idx=[f'{donor}_{condition}' for donor,condition,_ in keys]
    raw=np.stack([pseudobulk[key] for key in keys]); aggregated=np.asarray(raw@aggregation).astype(np.int64)
    keep=(aggregated>=10).sum(axis=0)>=4
    counts=pd.DataFrame(aggregated[:,keep],index=idx,columns=unique_symbols[keep])
    metadata=pd.DataFrame({'donor':pd.Categorical([k[0] for k in keys]),'condition':pd.Categorical([k[1] for k in keys],categories=['ctrl','stim'])},index=idx)
    print('FITTING',cell,len(available),'donor pairs',counts.shape[1],'genes',flush=True)
    dds=DeseqDataSet(counts=counts,metadata=metadata,design='~donor + condition',inference=inference,refit_cooks=False,quiet=True)
    dds.deseq2()
    stats=DeseqStats(dds,contrast=['condition','stim','ctrl'],inference=inference,alpha=0.05,quiet=True,independent_filter=False,cooks_filter=False)
    stats.summary()
    res=stats.results_df[['log2FoldChange','pvalue','padj']].rename(columns={'log2FoldChange':'log2_fold_change','pvalue':'p_value','padj':'adj_p_value'}).reset_index(names='gene')
    res.insert(1,'cell_type',cell)
    results.append(res)
    inferred[cell]=available;tested.append(cell)
    print('RESULT',cell,'fdr+effect',int(((res.adj_p_value<.05)&(res.log2_fold_change.abs()>1)).sum()),flush=True)
    pd.concat(results,ignore_index=True).to_csv(out/'de_results.csv',index=False)

res=pd.concat(results,ignore_index=True)
significant=(res.adj_p_value<.05)&(res.log2_fold_change.abs()>1)
all_sig=res[(res.cell_type=='all_cells')&significant]
induced=all_sig[all_sig.log2_fold_change>0].sort_values('log2_fold_change',ascending=False)
repressed=all_sig[all_sig.log2_fold_change<0].sort_values('log2_fold_change')
versions={name:pkg.version(name) for name in ['python-dateutil','numpy','pandas','scipy','matplotlib','scanpy','anndata','pydeseq2','statsmodels']}
import sys
versions['python']=sys.version.split()[0]
summary={'cell_types_analyzed':tested,'n_significant_per_cell_type':{c:int(significant[res.cell_type==c].sum()) for c in tested},'top_induced_genes':induced.gene.head(20).tolist(),'top_repressed_genes':repressed.gene.head(20).tolist(),'data_used':{'accessions':['GSM2560248 (control)','GSM2560249 (IFN-beta 6h)'],'files':[p.name for p in sorted(input_dir.glob('*.gz')) if p.name!='GSE96583_genes.txt.gz'], 'inspected_not_used':['GSE96583_genes.txt.gz (Ensembl IDs only; batch2 gene table provides source symbols)'],'labels_used':['ind (donor pairing)','cell (cell-type label)','multiplets (singlet filtering)','stim inspected; well accession used to define condition because of inconsistent stim labels'], 'metadata_stim_mismatches':dict(discrepancies)},'model':'Raw UMI pseudobulk by donor x condition x cell type; PyDESeq2 negative-binomial GLM design ~ donor + condition, Wald stim versus ctrl; >=10 UMIs in >=4 pseudobulks, BH within cell type. At least 10 QC singlet cells per donor/condition for cell-specific strata and >=5 paired donors.','software_used':versions}
(out/'summary.json').write_text(json.dumps(summary,indent=2))

# Sample-level cell composition; descriptive, not an independent-replicate DE analysis.
composition=samples.pivot_table(index=['donor','condition'],columns='cell_type',values='cells',aggfunc='sum',fill_value=0)
composition=composition.div(composition.sum(axis=1),axis=0)
fig,ax=plt.subplots(figsize=(12,5));bottom=np.zeros(len(composition))
for col in composition.columns:
    values=composition[col].to_numpy();ax.bar(range(len(composition)),values,bottom=bottom,label=col);bottom+=values
ax.set_xticks(range(len(composition)),['/'.join(x) for x in composition.index],rotation=65,ha='right');ax.set_ylabel('Fraction of passing singlets');ax.set_xlabel('Donor / condition');ax.legend(ncol=2,fontsize=8,bbox_to_anchor=(1,1));fig.tight_layout();fig.savefig(out/'qc_plots.png',dpi=170);plt.close(fig)
all_res=res[res.cell_type=='all_cells'].copy(); good=all_res.p_value.notna()&(all_res.p_value>0)&np.isfinite(all_res.log2_fold_change)
all_res=all_res[good];colors=np.where((all_res.adj_p_value<.05)&(all_res.log2_fold_change.abs()>1),'#cf4a32','#8c9094')
fig,ax=plt.subplots(figsize=(9,6));ax.scatter(all_res.log2_fold_change,-np.log10(all_res.p_value.clip(lower=1e-300)),s=5,c=colors,alpha=.45,rasterized=True)
ax.axhline(-np.log10(.05),c='gray',ls=':',lw=.8);ax.axvline(-1,c='gray',ls=':',lw=.8);ax.axvline(1,c='gray',ls=':',lw=.8)
ax.set_xlabel('Stimulated vs control log2 fold change (pseudobulk)');ax.set_ylabel('-log10 unadjusted Wald p-value');ax.set_title('All cells, donor-paired');fig.tight_layout();fig.savefig(out/'volcano_plot.png',dpi=170);plt.close(fig)

lines=['GSE96583: 6-hour IFN-beta response in pooled human PBMCs','Source: NCBI GEO GSE96583 series SOFT, GSM2560248 and GSM2560249 batch-2 supplementary files. GEO series SOFT: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE96nnn/GSE96583/soft/GSE96583_family.soft.gz','',f'Input: {len(qc)} cells, {len(features)} Ensembl-indexed features, {len(unique_symbols)} unique source gene symbols. Two batch-2 wells; batch-1 experiments A/B/C were excluded because they are not the paired stimulation experiment.',f'Per-cell metadata: ind (8 donor IDs), cell (provided cell type), multiplets (singlet/doublet/ambs) and stim (inspected). GEO accession/well identifies condition: GSM2560248 control; GSM2560249 stimulated. Metadata stim disagrees with well for '+str(dict(discrepancies))+' cells; the accession-based condition is used throughout (especially the 313 stim-well cells labeled ctrl in metadata). These cells are retained if otherwise passing QC; metadata inconsistency is a limitation.','', 'QC: retained singlets with >=200 detected genes and <=20% mitochondrial UMIs; ambiguous calls and doublets removed. This does not detect within-donor or uncaught doublets. No upper library-size filter; high-quality activated immune cells can have many UMIs. Source MT- features are present but contain zero mapped counts in these matrices, so mitochondrial QC is uninformative. Missing cell labels excluded only from cell-type pseudobulks. No normalization or log transform applied to raw count matrices before model fitting; PyDESeq2 estimates size factors.','', 'Per-condition QC counts:',qc.groupby(['condition','multiplets','pass_qc']).size().to_string(),'','Model: sum raw UMI counts within each donor/condition/cell-type and across all cells for an overall test. Only donors with >=10 passing cells in each condition enter each cell-type test; >=5 paired donors needed. Test gene symbols with >=10 counts in >=4 pseudobulk samples; duplicated gene symbols summed over source Ensembl features. PyDESeq2 negative-binomial GLM with donor fixed effects and condition (~ donor + condition), Wald stim-versus-control contrast. Benjamini-Hochberg within each comparison, independent filtering and Cook filtering off; no LFC shrinkage. Gene universe differs across cell types. Missing/untestable p-values remain blank in CSV. Donors, not cells, are the replication unit.','', 'Donor pairs per comparison: '+str({k:len(v) for k,v in inferred.items()}),'Tested genes per comparison: '+str(res.groupby('cell_type').size().to_dict()),'Significant genes (FDR <0.05 AND abs(log2FC)>1): '+str(summary['n_significant_per_cell_type']),'All-cells strongest induced: '+', '.join(summary['top_induced_genes']),'All-cells strongest repressed: '+', '.join(summary['top_repressed_genes']),'','Interpretation: significant positive/negative contrasts identify induced/repressed transcript abundance after six hours, conditional on donor and QC selection. Cell-type-specific signals and counts differ, but comparing significance counts is not a formal test of interaction and is affected by expression depth and abundance. A stimulated-vs-control contrast within each type cannot establish direct cytokine signaling, and the all-cells contrast may reflect shifts in cell composition.','Limitations: each condition is one pooled well/library, confounded with technical effects; donor pairing helps biological variation but does not replicate treatment wells. Provided cell labels may be imperfect or treatment-sensitive. Pseudobulk sample depth and differential cell recovery may alter estimates. Sparse types are underpowered; untested types/genes should not be interpreted as nonresponsive. MT QC is ineffective for this dataset, and reported doublet calls may be imperfect. Effects are conditional on the 8 included donors and 6-hour IFN-beta treatment; no kinetic or independent-cohort inference.','', 'Software versions: '+str(versions),'Script: '+str(Path(__file__).resolve())]
lines.insert(lines.index('Interpretation: significant positive/negative contrasts identify induced/repressed transcript abundance after six hours, conditional on donor and QC selection. Cell-type-specific signals and counts differ, but comparing significance counts is not a formal test of interaction and is affected by expression depth and abundance. A stimulated-vs-control contrast within each type cannot establish direct cytokine signaling, and the all-cells contrast may reflect shifts in cell composition.'), 'Cell-type findings (FDR <0.05 and abs(log2FC)>1): IFIT1/IFIT3/RSAD2 are induced across tested lymphoid and myeloid types. CD14+ monocytes have induced CCL8/CXCL10/CXCL11 and repressed CLEC5A/VCAN/MMP9; FCGR3A+ monocytes also induce CCL8 and repress CLEC5A/VCAN. B cells induce IFIT1 and TNFSF10 while repressing SPI1. CD4 and CD8 T cells and NK cells induce IFIT1/IFIT3; CD8 T cells repress FGFBP2. Dendritic cells induce CXCL10 and repress IL1R2, but use only 6 qualifying pairs. CD14+ monocytes have more passing genes than other types in this analysis, whereas CD8 T cells have fewer, partly reflecting depth and cell counts; this is not evidence of a formally tested difference in responsiveness. Very large LFC for sparse chemokines can be unstable, and apparent chemokine transcription in lymphocytes could also reflect ambient RNA or misclassified cells.')
lines.insert(lines.index('Limitations: each condition is one pooled well/library, confounded with technical effects; donor pairing helps biological variation but does not replicate treatment wells. Provided cell labels may be imperfect or treatment-sensitive. Pseudobulk sample depth and differential cell recovery may alter estimates. Sparse types are underpowered; untested types/genes should not be interpreted as nonresponsive. MT QC is ineffective for this dataset, and reported doublet calls may be imperfect. Effects are conditional on the 8 included donors and 6-hour IFN-beta treatment; no kinetic or independent-cohort inference.'), 'Model diagnostic: PyDESeq2 parametric dispersion-trend fitting warned of nonconvergence for CD8 T cells and FCGR3A+ monocytes and automatically used a mean-based dispersion trend; interpret their FDRs with additional caution. Megakaryocytes were not tested because only 4 paired donors had >=10 QC cells in both conditions. No explicit donor-by-condition interaction was tested.')
(out/'Analysis report.txt').write_text('\n'.join(lines)+'\n')
print('DONE',len(res),'rows',summary['n_significant_per_cell_type'],flush=True)
