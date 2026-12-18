"""Reproduce data-driven DLPFC domains from the supplied, unlabeled h5ad.
Run explore.py first to generate expr_1p0_lam1.csv (exploratory parameter scan).
"""
import os, json, sys, importlib.metadata as md
os.environ['OPENBLAS_NUM_THREADS']='2'; os.environ['OMP_NUM_THREADS']='2'
import numpy as np,pandas as pd,scanpy as sc,scipy,scipy.sparse as sp,sklearn,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.neighbors import NearestNeighbors
from scipy.sparse.csgraph import connected_components
ROOT=os.environ.get('OMICS_OUTPUT_DIR', 'outputs')
INPUT=os.environ.get('OMICS_INPUT_FILE', 'inputs/DLPFC_151673_agent_input.h5ad')
os.makedirs(ROOT, exist_ok=True)
a=sc.read_h5ad(INPUT); spot_ids=a.obs_names.copy();coords=np.asarray(a.obsm['spatial'],dtype=float)
assert a.obs_names.is_unique and a.var_names.is_unique and np.isfinite(coords).all()
raw=a.X.copy(); totals=np.asarray(raw.sum(axis=1)).ravel(); detected=np.asarray((raw>0).sum(axis=1)).ravel()
mt=np.asarray(a.var_names.str.startswith('MT-')); mt_fraction=np.asarray(raw[:,mt].sum(axis=1)).ravel()/totals
assign=pd.read_csv(ROOT+'/expr_1p0_lam1.csv',dtype={'spot_id':str,'domain_id':str})
assert len(assign)==a.n_obs and assign.spot_id.tolist()==spot_ids.tolist() and assign.domain_id.notna().all()
assign[['spot_id','domain_id']].to_csv(ROOT+'/spatial_domains.csv',index=False)
a.obs['domain_id']=pd.Categorical(assign.domain_id.to_numpy())
sc.pp.filter_genes(a,min_cells=10)
a=a[:,~np.asarray(a.var_names.str.startswith('MT-'))].copy()
sc.pp.normalize_total(a,target_sum=10000)
normalized=a.X.copy()
sc.pp.log1p(a)
sc.tl.rank_genes_groups(a,'domain_id',method='wilcoxon',corr_method='benjamini-hochberg',tie_correct=True,n_genes=a.n_vars)
rows=[]; evidence={}; interpretations={}; marker_summary={}; metrics={}
coords_nn=NearestNeighbors(n_neighbors=7).fit(coords).kneighbors(coords,return_distance=False)[:,1:]
labels=assign.domain_id.to_numpy(); neighbor_frac=float(np.mean(labels[:,None]==labels[coords_nn]))
expected=float(sum((labels==j).mean()**2 for j in a.obs['domain_id'].cat.categories))
for d in a.obs['domain_id'].cat.categories:
 mask=labels==d
 df=sc.get.rank_genes_groups_df(a,group=d)
 keep=(df['scores']>0)&(df['pvals_adj']<.05)
 # Log2 ratio of arithmetic mean normalized counts per 10k, with 0.1 pseudocount.
 x1=np.asarray(normalized[mask,:].mean(axis=0)).ravel()
 x0=np.asarray(normalized[~mask,:].mean(axis=0)).ravel()
 effects=np.log2((x1+.1)/(x0+.1))
 eff=dict(zip(a.var_names,effects)); avg=dict(zip(a.var_names,x1))
 df=df.loc[keep].copy();df['effect_size']=df['names'].map(eff)
 df=df[df.effect_size>.25].copy();df['rank']=np.arange(1,len(df)+1)
 for row in df.head(150).itertuples(index=False):
  rows.append({'domain_id':d,'gene':row.names,'effect_size':float(row.effect_size),'p_value':float(row.pvals),'adjusted_p_value':float(row.pvals_adj),'rank':int(row.rank)})
 top=df.loc[~df['names'].str.match(r'^(MT-|RPL|RPS)'), 'names'].head(12).tolist()
 marker_summary[d]=top
 sidx=np.flatnonzero(mask); small=sp.coo_matrix((np.ones(mask.sum()*6), (np.repeat(np.arange(len(sidx)),6),np.searchsorted(sidx,coords_nn[mask].ravel()))),shape=(len(sidx),len(sidx))) if False else None
 adj=sp.csr_matrix((np.ones(a.n_obs*6),(np.repeat(np.arange(a.n_obs),6),coords_nn.ravel())),shape=(a.n_obs,a.n_obs));adj=adj.maximum(adj.T)
 cc,comp=connected_components(adj[mask,:][:,mask],directed=False)
 largest=int(np.bincount(comp).max())
 metrics[d]={'spots':int(mask.sum()),'local_same_domain_fraction':round(float(np.mean(labels[coords_nn[mask]]==d)),3),'largest_spatial_component_fraction':round(largest/int(mask.sum()),3),'spatial_components':int(cc),'median_spatial_xy':[float(v) for v in np.median(coords[mask],axis=0)],'median_umi':float(np.median(totals[mask])),'median_mito_fraction':round(float(np.median(mt_fraction[mask])),3)}
 ev=[]
 for gene in top[:6]:
  r=df.loc[df.names==gene].iloc[0]
  ev.append({'gene':gene,'log2_mean_normalized_ratio':round(float(r.effect_size),3),'adjusted_p_value':float(r.pvals_adj),'domain_mean_counts_per_10k':round(float(avg[gene]),2)})
 evidence[d]={'markers':ev,'spatial_metrics':metrics[d]}
 print(d,metrics[d],'markers',[(g,round(eff[g],2)) for g in top],flush=True)
assert len(rows)>0
pd.DataFrame(rows,columns=['domain_id','gene','effect_size','p_value','adjusted_p_value','rank']).to_csv(ROOT+'/domain_markers.csv',index=False)
interpretations={
 '0':'Neuronal-rich cortical territory, distinguished by neuronal structural and synaptic transcripts (NEFL, SNAP25, TUBA1B); precise cortical layer uncertain.',
 '1':'Upper/supragranular-like cortical territory, suggested by CUX2, CALB2, HPCAL1 and CAMK2N1; layer assignment remains a hypothesis without histology.',
 '2':'Myelin-rich white-matter-like compartment, supported by coordinated MOBP, MAG, MBP, PLP1, CNP, and MOG enrichment.',
 '3':'Mixed transcriptomic patch with epithelial/immune-response-like signals (KRT19, HLA-B, IFI27) and neuronal signals; likely noncanonical tissue/technical signal, not confidently an anatomical layer.',
 '4':'Peripheral/edge-like territory with glial/vascular-associated candidates (CLU, SLC1A2, DES, ACTA2) and comparatively low UMI; susceptible to quality or dissection-edge effects.',
 '5':'Neuronal-rich territory with unusual secretory/epithelial-like transcripts (SCGB2A2, TFF1, MGP); a distinct expression domain, but anatomical identity uncertain and possible contamination.',
 '6':'Spatially less cohesive mixed/intermediate territory with neuronal (DIRAS2, SLC17A7, SEMA3E) and unusual epithelial-associated (KRT17, SCGB1D2) signals; not confidently an anatomical layer or gray-white interface.'}
version={k:md.version(k) for k in ['scanpy','anndata','numpy','pandas','scipy','scikit-learn','matplotlib','igraph','leidenalg']}
answers={'dataset_id':'DLPFC_151673','spots_input':int(len(spot_ids)),'spots_analyzed':int(len(assign)),'n_domains':int(assign.domain_id.nunique()),'domain_interpretations':interpretations,'domain_markers':marker_summary,'supporting_evidence':evidence,'model':'Unsupervised log1p(counts/spot × 10000) on genes detected in >=10 spots; exclude mitochondrial genes, 3000 HVGs, 25 PCs, expression 20-NN Leiden resolution 1.0 (seed 17), then spatial local denoising by 8 nearest coordinates and expression-centroid penalty (lambda 1; 12 synchronous iterations). Domain-wise exploratory Wilcoxon rank-sum, tie correction, BH adjustment, log2 ratio of mean normalized abundance with 0.1 pseudocount. No reference labels used.','software_used':{'python':sys.version.split()[0],**version},'limitations':['One tissue section, no independent biological replicates or histology; anatomical layers are hypotheses, not validated labels.','Spatial spots mix cells and ambient RNA; edge/secretory/epithelial signals may reflect contamination, handling, or local biology and cannot be resolved here.','Clustering and spatial smoothing use the same expression data as marker tests; marker p-values are descriptive, not independent validation; spatial dependence further inflates nominal significance.','Domain identities, boundaries and number depend on preprocessing, Leiden resolution and smoothing. No hidden/reference labels or external anatomical labels were used.','All spots were retained despite variable UMI/mitochondrial fractions to avoid creating spatial holes; low-quality spots may affect assignments.','Effect size is log2 ratio of arithmetic mean library-normalized counts with pseudocount 0.1, not a bulk differential-expression estimate.'], 'spatial_coherence':{'six_nearest_neighbor_same_domain_fraction':round(neighbor_frac,3),'independent_label_frequency_expectation':round(expected,3)},'quality_control':{'median_umi':float(np.median(totals)),'median_detected_genes':float(np.median(detected)),'median_mito_fraction':round(float(np.median(mt_fraction)),3),'spots_over_20pct_mito':int(sum(mt_fraction>.2))}}
assert set(interpretations)==set(marker_summary)==set(evidence)==set(assign.domain_id.unique())
with open(ROOT+'/answers.json','w') as f: json.dump(answers,f,indent=2,allow_nan=False)
fig,ax=plt.subplots(figsize=(9,8)); cmap=plt.get_cmap('tab10');
for d in sorted(assign.domain_id.unique(),key=int):
 mask=labels==d
 ax.scatter(coords[mask,0],coords[mask,1],s=14,color=cmap(int(d)),label=f'{d} (n={mask.sum()})',linewidths=0,alpha=.92)
ax.invert_yaxis();ax.set_aspect('equal');ax.set_xlabel('Original spatial x coordinate');ax.set_ylabel('Original spatial y coordinate (image downward)');ax.set_title('DLPFC 151673: unsupervised spatial expression domains');ax.legend(title='Domain',markerscale=2,bbox_to_anchor=(1.02,1),loc='upper left');fig.tight_layout();fig.savefig(ROOT+'/spatial_domains.png',dpi=200,bbox_inches='tight');plt.close(fig)
report=['DLPFC 151673 | spatial gene-expression domain analysis','Source: supplied local h5ad only; no reference, anatomical, or hidden labels used.','',f'Input spots: {len(spot_ids)}; analyzed spots: {len(assign)}; genes in source: {raw.shape[1]}; domains: {assign.domain_id.nunique()}.',f'Original counts are sparse and integer-valued. Median library size {np.median(totals):.0f}; detected genes {np.median(detected):.0f}; median MT fraction {np.median(mt_fraction):.3f}. {sum(mt_fraction>.2)} spots exceed 20% MT; retained to avoid spatial holes.','', 'Preprocessing and domain inference:',answers['model'],'Exploratory checks: expression Leiden resolution 0.3/0.5/0.7/1.0 and smoothing lambda 0/1/2/3; also assessed spatial-neighbor graph resolutions 0.2-1.6. Chosen resolution 1.0/lambda 1 preserves seven sizeable molecular groups with six-neighbor concordance '+str(round(neighbor_frac,3))+' against label-frequency expectation '+str(round(expected,3))+'. Seven is data-driven, not fixed a priori.','', 'Domain findings (original x/y coordinates, not inferred barcodes):']
for d in sorted(interpretations,key=int):
 m=metrics[d]; report += [f"Domain {d}: {interpretations[d]}",f"  n={m['spots']}; median xy={m['median_spatial_xy']}; median UMI={m['median_umi']:.0f}; local agreement={m['local_same_domain_fraction']}; largest connected component fraction={m['largest_spatial_component_fraction']}; components={m['spatial_components']}.",'  Non-mito/ribosomal top markers (data-derived): '+', '.join(marker_summary[d]),'  Example evidence: '+'; '.join(f"{v['gene']} log2 ratio={v['log2_mean_normalized_ratio']}, BH p={v['adjusted_p_value']:.2g}" for v in evidence[d]['markers']),'']
report+=['Inferred spatial organization: coordinates and plot provide direct evidence for location; domain 2 forms a myelin-rich territory, while domains 0/1 have neuronal/upper-layer-like signatures, with uncertain intermediate or peripheral territories 3-6. Coordinate axes are image coordinates; without section orientation, do not infer a physical cortical depth direction.','', 'Marker-statistics scope: domain vs all other spots, two-sided Wilcoxon rank-sum with tie correction; BH-adjusted within each group across all analyzed genes. CSV contains at most 150 positive-score markers per domain with BH p<0.05 and log2 mean ratio>0.25, ranked by Wilcoxon score. Adjusted p=0 means floating-point numerical underflow, not proof of a zero probability.','', 'Uncertainty / limitations:']+['- '+x for x in answers['limitations']]+['','Reproducibility: source file '+INPUT,'Scripts: explore.py (parameter checks, expression/spatial assignments); analyze.py (markers, outputs). Versions: '+json.dumps(version,sort_keys=True),'Output assignments retain original spot identifiers; coordinates are preserved by identity in the source file and shown without transformation in spatial_domains.png.']
with open(ROOT+'/Analysis report.txt','w') as f:f.write('\n'.join(report)+'\n')
# Integrity check at write time: exactly the same identifiers in source order.
assert pd.read_csv(ROOT+'/spatial_domains.csv').spot_id.tolist()==spot_ids.tolist()
assert set(pd.read_csv(ROOT+'/domain_markers.csv',dtype={'domain_id':str}).domain_id)==set(assign.domain_id)
print('wrote',len(rows),'marker rows; neighbor agreement',neighbor_frac,'expected',expected,flush=True)
