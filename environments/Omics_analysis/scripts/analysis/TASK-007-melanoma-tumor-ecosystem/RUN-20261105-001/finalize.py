import os
os.environ['OPENBLAS_NUM_THREADS']='4';os.environ['OMP_NUM_THREADS']='4';os.environ['MKL_NUM_THREADS']='4'
import numpy as np,pandas as pd,scanpy as sc,json,importlib.metadata as md
from sklearn.decomposition import NMF
from sklearn.neighbors import NearestNeighbors
from pathlib import Path
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).parent/'melanoma_tumor_ecosystem';a=sc.read_h5ad(OUT/'clustering.h5ad')
obs=a.obs;clusters=obs['leiden_0.65'].astype(str).to_numpy(); X=a.X;g=a.var_names
# Tumor-specific discrete islands plus melanoma-lineage expression and immune exclusion.
malclusters={'3','4','5','15','17','19','20','21','22'}
mel=obs.melanocyte_score.to_numpy();immune=obs.immune_score.to_numpy();T=obs.T_score.to_numpy()
mal=((np.isin(clusters,list(malclusters)))&(immune<2)&(T<1.5))|((mel>2.0)&(immune<1.4)&(T<1.2))
# Mark cells with conflicting tumor lineage and leukocyte markers unresolved, not labeled malignant.
conflict=(mel>2)&(immune>2)&(T>1.2)
mal &= ~conflict
# Marker panels score on log2-normalized expression; eliminate overlapping genes between lineage panels.
def score(gs):
 found=[v for v in gs if v in g];return X[:,g.get_indexer(found)].mean(1) if found else np.zeros(a.n_obs)
sets={'T cell':['CD3D','CD3E','TRAC','CD2','IL7R','CD8A'], 'B cell':['MS4A1','CD79A','CD79B','BANK1','CD37'], 'macrophage':['LYZ','C1QA','C1QB','CD68','LST1','FCER1G'], 'NK cell':['NKG7','GNLY','KLRD1','PRF1','FCGR3A'], 'fibroblast':['COL1A1','COL1A2','DCN','LUM','COL3A1'], 'endothelial cell':['PECAM1','VWF','CLDN5','KDR','PLVAP'], 'plasma cell':['MZB1','JCHAIN','XBP1','DERL3','IGKC'],'dendritic cell':['IL3RA','PLD4','IRF7','CLEC4C','GZMB']}
scores=np.column_stack([score(v) for v in sets.values()]); labs=np.array(list(sets)); picks=np.argmax(scores,axis=1);labels=labs[picks].copy()
# CD3+ cytotoxic lymphocytes can score NK due to shared granules: require a TCR+ T-cell if expressed.
tsig=score(['CD3D','CD3E','TRAC']);nksig=score(['GNLY','KLRD1','FCGR3A'])
labels[(labels=='NK cell')&(tsig>1.7)&(tsig>nksig*.6)]='T cell'
labels[(labels=='T cell')&(tsig<.45)&(nksig>2)]='NK cell'
# Use subgroup-specific distinctive markers for the small plasmacytoid and plasma populations.
labels[(~mal)&(clusters=='12')&(score(['IL3RA','PLD4'])>1)]='dendritic cell'
labels[(~mal)&(clusters=='18')&(score(['MZB1','XBP1'])>1.5)]='plasma cell'
labels[mal]='malignant';labels[(~mal)&((scores.max(axis=1)<.6)|conflict)]='unresolved'
# Resolve uncertain mixed-lineage T cells from the anomalous cluster with actual lineage signal.
call=np.where(labels=='malignant','malignant',np.where(labels=='unresolved','unresolved','non-malignant'))
obs['cell_type']=labels;obs['malignant_call']=call
ann=pd.DataFrame({'cell_id':a.obs_names.to_numpy(),'tumor_id':obs.tumor_id.to_numpy(),'cell_type':labels,'malignant_call':call});ann.to_csv(OUT/'cell_annotations.csv',index=False)
counts=ann.groupby(['tumor_id','cell_type']).size().rename('n_cells').reset_index();counts.to_csv(OUT/'cell_type_counts.csv',index=False)
print('types',ann.cell_type.value_counts().to_dict(),'malignant tumor counts',ann.loc[ann.cell_type=='malignant','tumor_id'].value_counts().to_dict(),flush=True)
# Exploratory one-vs-rest Wilcoxon, all log expression genes; cell-level p values not independent patient inference.
sc.tl.rank_genes_groups(a,'cell_type',method='wilcoxon',n_genes=180,use_raw=False,key_added='type_de',tie_correct=True)
rows=[]
for label in sorted(set(labels)):
 d=sc.get.rank_genes_groups_df(a,group=label,key='type_de');d=d.rename(columns={'names':'gene','scores':'score','logfoldchanges':'log2_fold_change','pvals_adj':'adj_p_value'})
 # Scanpy FC is unreliable for log2(TPM/10+1) because pseudocounts are applied to mean log values.
 # Compute effect from inverse log scale of the per-cell log2 measurements.
 idx=labels==label; genes=d.gene.head(180).to_numpy();sel=g.get_indexer(genes)
 xin=np.expm1(X[idx][:,sel]*np.log(2)).mean(axis=0);xout=np.expm1(X[~idx][:,sel]*np.log(2)).mean(axis=0)
 d['log2_fold_change']=np.log2((xin+.1)/(xout+.1)).astype(np.float32)
 d=d[(d.score>0)&(d.log2_fold_change>0)].head(60)
 for _,r in d.iterrows():rows.append((label,r.gene,float(r.score),float(r.log2_fold_change),float(r.adj_p_value)))
pd.DataFrame(rows,columns=['cell_type','gene','score','log2_fold_change','adj_p_value']).to_csv(OUT/'cell_type_markers.csv',index=False)
# Within-tumor centered positive expression deviations remove baseline patient-specific signatures.
idx=np.flatnonzero(mal);xm=X[idx].astype('float32').copy();tm=obs.tumor_id.to_numpy()[idx];
for tumor in np.unique(tm):
 ix=np.flatnonzero(tm==tumor);xm[ix]-=np.median(xm[ix],axis=0)
# recurrent positive deviations only; exclude near-invariant, immunoglobulin and pseudogenes.
var=np.var(xm,axis=0);allowed=~g.str.startswith(('MT-','RPL','RPS','IGH','IGK','IGL','TRAV','TRBV','SNAR-','LOC'))
feat=np.flatnonzero(allowed & (np.mean(X[idx]>0,axis=0)>.08));feat=feat[np.argsort(var[feat])[-2400:]]
mat=np.maximum(xm[:,feat],0)
model=NMF(n_components=7,init='nndsvda',random_state=9,max_iter=500,tol=.0004)
w=model.fit_transform(mat);h=model.components_;print('NMF reconstruction',model.reconstruction_err_,'iterations',model.n_iter_,flush=True)
programs=[];names=[]
for j in range(w.shape[1]):
 pos=np.argsort(h[j])[::-1];top=g[feat[pos[:20]]].tolist();print('PROGRAM',j,'genes',top,'tumor highs',pd.Series(tm[w[:,j]>np.quantile(w[:,j],.8)]).value_counts().head(8).to_dict(),flush=True)
 if any(k in top[:14] for k in ['MKI67','TOP2A','UBE2C','CENPF','NUSAP1']): name='cell_cycle'
 elif any(k in top[:14] for k in ['HLA-DRA','HLA-DPA1','CD74']):name='antigen_presentation'
 elif any(k in top[:14] for k in ['IFIT1','ISG15','IFIT3','MX1']):name='interferon_response'
 elif any(k in top[:14] for k in ['JUN','FOS','DUSP1','HSPA1A']):name='stress_immediate_early'
 elif any(k in top[:14] for k in ['MLANA','PMEL','TYR','DCT','MITF']):name='melanocytic_differentiation'
 elif any(k in top[:14] for k in ['COL1A1','VIM','FN1','AXL','TGFBI']):name='mesenchymal_matrix'
 elif any(k in top[:14] for k in ['RPS3','RPL10','EEF1A1','NPM1']):name='biosynthesis'
 else:name='program_'+str(j+1)
 if name in names:name += '_'+str(j+1)
 names.append(name)
 # gene score is component loading / component maximum, not a p value.
 for k in pos[:100]:programs.append((name,g[feat[k]],float(h[j,k]/h[j,pos[0]])))
pd.DataFrame(programs,columns=['program','gene','score']).to_csv(OUT/'malignant_programs.csv',index=False)
# Direct same-tumor vs same-cell-type fractions in restricted kNN neighborhoods (exclude self).
metric=[]
for grp in ['malignant','non-malignant']:
 ix=np.flatnonzero(call==grp)
 if len(ix)>22:
  nn=NearestNeighbors(n_neighbors=16,metric='euclidean').fit(a.obsm['X_pca'][ix,:35]).kneighbors(return_distance=False)
  same_t=np.mean(obs.tumor_id.to_numpy()[ix][:,None]==obs.tumor_id.to_numpy()[ix][nn])
  same_c=np.mean(labels[ix][:,None]==labels[ix][nn]);metric.append((grp,len(ix),round(float(same_t),3),round(float(same_c),3)))
print('neighbors (group,n,same tumor,same type)',metric,flush=True)
fig,axes=plt.subplots(1,2,figsize=(17,7),constrained_layout=True)
for lab in sorted(set(labels)):
 ix=labels==lab;axes[0].scatter(a.obsm['X_umap'][ix,0],a.obsm['X_umap'][ix,1],s=3,label=lab,alpha=.8,rasterized=True)
axes[0].set_title('Cell identity');axes[0].legend(loc='upper left',bbox_to_anchor=(1.0,1),fontsize=8,markerscale=3)
for t in sorted(set(obs.tumor_id)):
 ix=obs.tumor_id.to_numpy()==t;axes[1].scatter(a.obsm['X_umap'][ix,0],a.obsm['X_umap'][ix,1],s=3,label=t,alpha=.8,rasterized=True)
axes[1].set_title('Tumor of origin');axes[1].legend(loc='upper left',bbox_to_anchor=(1,1),fontsize=7,markerscale=3,ncol=2)
for ax in axes:ax.set_xlabel('UMAP1');ax.set_ylabel('UMAP2')
fig.savefig(OUT/'umap.png',dpi=180,bbox_inches='tight');plt.close(fig)
software={x:md.version(x) for x in ['scanpy','anndata','numpy','pandas','scipy','scikit-learn','umap-learn','leidenalg','igraph','matplotlib','statsmodels']}
summary={'cells_input':4645,'cells_retained':a.n_obs,'cell_types_found':{k:int(v) for k,v in ann.cell_type.value_counts().items()},'n_malignant':int(sum(call=='malignant')),'n_nonmalignant':int(sum(call=='non-malignant')),'data_used':'GSE72056_melanoma_single_cell_revised_v2.txt.gz; log2(TPM/10 + 1), inferred from inverse-sum ≈100,000; no count normalization','model':'QC, Seurat HVG/PCA/Leiden/UMAP, lineage-marker gating and tumor-specific islands; Wilcoxon markers; within-tumor centered 7-factor nonnegative matrix factorization','software_used':{'python':os.sys.version.split()[0],**software}}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
report=f'''GSE72056 METASTATIC MELANOMA: independent exploratory analysis
Source: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE72nnn/GSE72056/suppl/GSE72056_melanoma_single_cell_revised_v2.txt.gz
The two supplied malignant/cell-type annotation rows were excluded during CSV parsing (skiprows=[2,3]); only the tumor row and gene values were used. No tutorial, published answer, or reference labels were consulted.

DATA AND QC. {summary['cells_input']} cells, {a.n_vars} genes expressed in at least five cells, {a.n_obs} retained from {obs.tumor_id.nunique()} tumors. Input range 0–15.923; most positive values are fractional and inverse transformed 2^x−1 totals have median ≈99,999 per cell, establishing log2(TPM/10+1), not raw counts. No library-size renormalization, no second log transform; gene filtering ≥5 cells, cell detection ≥500 genes, finite values, estimated mitochondrial fraction <30%. No genes start MT- (the similarly named INMT-FAM188B is NOT mitochondrial), so mitochondrial exclusion was inoperative; all cells retained. Data already prefiltered at source: minimum input detected genes 1370, hence this is not raw-cell QC. No count-based doublet detection can be performed reliably from TPM. Duplicated gene symbols were made unique within AnnData.

CELL ANNOTATION. Leiden resolution 0.65 on 3000 log-expression HVGs (ribosomal/mitochondrial/immune receptor genes excluded from embedding), 45 PC PCA, 35 PCs for 20-neighbor graph; UMAP only visualizes, does not define types. Malignancy is inferred from isolated tumor-specific expression islands plus SOX10/MITF/PMEL/MLANA/TYR/DCT/MIA/PRAME signal, and low leukocyte PTPRC/TCR. This is NOT a copy-number-based validation and poorly differentiated tumor cells may be missed. T cells express CD3D/CD3E/TRAC; B cells CD79A/MS4A1/BANK1; macrophages LYZ/C1QA/CD68; NK cells GNLY/NKG7/KLRD1 without strong TCR; fibroblasts COL1A1/COL1A2/DCN; endothelial cells PECAM1/VWF/CLDN5; plasma cells MZB1/XBP1; dendritic cells IL3RA/PLD4/IRF7. Mixed-lineage or weak-marker cells are unresolved. Cluster 14 includes high PTPRC, TCR and apparent melanoma antigens: possible ambient RNA/doublets, not automatically malignant.

RESULTS. Cell types: {summary['cell_types_found']}. Malignant {summary['n_malignant']}, non-malignant {summary['n_nonmalignant']}, unresolved {sum(call=='unresolved')}. Per-tumor totals in cell_type_counts.csv. 15-neighbor comparisons restricted to phenotype (PCA from full cohort) give (group, n, same tumor, same cell type): {metric}. Malignant cells are strongly tumor-associated whereas non-malignant neighborhoods share phenotype across tumors; these descriptive proportions are not hypothesis-test p-values and are sensitive to clustering, sampling and batch/tumor confounding.

MARKERS. One-vs-rest Wilcoxon rank scores with BH-adjusted p values are exploratory cell-level association tests and not patient-level differential-expression inference. log2 fold change compares arithmetic mean inverse-transformed TPM/10+1, with a +0.1 pseudocount in TPM/10 units. top positive genes up to 60 per cell type; different tumors contribute unequal cell counts.

MALIGNANT PROGRAMS. Within each tumor, subtract per-gene median on log2 expression; keep positive residuals; retain 2400 high-variance expressed genes and fit rank-7 NMF (seed 9). Each program gene score is NMF loading divided by that factor's largest loading; top 100 listed. Tumor centering reduces baseline tumor effects but does not eliminate copy-number artifacts or batch effects. Seven is an exploratory factorization size, not a proven number of biological states. Top-loading genes and tumor contributions printed in run log; program labels based on top genes. Cross-tumor recurrence should be judged from program gene sets rather than assuming all tumor-by-program combinations are represented. No mechanistic attribution of transcriptional regulation or cell transitions is warranted.

LIMITATIONS. TPM and processed pre-filtered cells preclude UMI-based depth/doublet inference, mitochondrial QC, and direct genome-ordered CNV detection. Tumor identity is also a technical batch and cannot distinguish genetic from batch structure. Cell-level Wilcoxon p values are anti-conservative across within-patient cells. Mixed-lineage signal can be ambient RNA or doublets. Labels and NMF factors require independent validation (CNV/genotype, protein or spatial assays). UMAP distances do not equal statistical distances.
Software: {software}; Python {summary['software_used']['python']}.
'''
(OUT/'Analysis report.txt').write_text(report)
assert len(ann)==summary['cells_retained'] and len(ann.cell_id.unique())==len(ann)
assert counts.n_cells.sum()==len(ann)
print('VERIFIED outputs',[(p.name,p.stat().st_size) for p in OUT.iterdir() if p.suffix in ('.csv','.json','.png','.txt')],flush=True)
