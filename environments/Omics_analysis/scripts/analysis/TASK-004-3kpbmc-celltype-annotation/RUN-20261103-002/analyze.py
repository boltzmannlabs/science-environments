"""PBMC3K de novo QC/clustering. Use activated scrnaseq_celltype_annotation."""
import json
import os
from pathlib import Path
import sys
import warnings
import importlib.metadata as md
import numpy as np
import pandas as pd
import scanpy as sc
import scrublet as scr
from scipy import sparse

BASE = Path(__file__).resolve().parent
IN = BASE / 'input/filtered_gene_bc_matrices/hg19'
OUT = BASE / 'output'
WORK = BASE / 'work'
OUT.mkdir(exist_ok=True)
WORK.mkdir(exist_ok=True)
SEED = 42
np.random.seed(SEED)

if len(sys.argv) == 1 or sys.argv[1] == 'preprocess':
    adata = sc.read_10x_mtx(IN, var_names='gene_symbols', make_unique=True)
    assert adata.obs_names.is_unique and (adata.X.data >= 0).all() and np.all(adata.X.data == np.floor(adata.X.data))
    adata.var['mt'] = adata.var_names.str.upper().str.startswith('MT-')
    adata.var['ribo'] = adata.var_names.str.upper().str.match(r'^RP[SL]')
    sc.pp.calculate_qc_metrics(adata, qc_vars=['mt','ribo'], percent_top=None, inplace=True)
    input_cells = adata.n_obs
    qc_mask = (adata.obs.n_genes_by_counts >= 200) & (adata.obs.n_genes_by_counts <= 2500) & (adata.obs.total_counts >= 500) & (adata.obs.pct_counts_mt < 10)
    adata = adata[qc_mask].copy()
    qc_passing = adata.n_obs
    adata.X = adata.X.tocsr()
    scrub = scr.Scrublet(adata.X, expected_doublet_rate=0.06, random_state=SEED)
    scores, preds = scrub.scrub_doublets(min_counts=2, min_cells=3, min_gene_variability_pctl=85, n_prin_comps=30, verbose=False)
    adata.obs['doublet_score'] = scores
    adata.obs['predicted_doublet'] = preds
    print('QC passing',qc_passing,'Scrublet auto threshold',scrub.threshold_,'predicted doublets',int(preds.sum()),'score quantiles',np.quantile(scores,[0,.5,.9,.95,.99,1]),flush=True)
    adata = adata[~preds].copy()
    doublets_removed = int(preds.sum())
    sc.pp.filter_genes(adata, min_cells=3)
    adata.layers['counts'] = adata.X.copy()
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, layer='counts', flavor='seurat_v3', n_top_genes=2000, subset=False)
    sc.tl.pca(adata, n_comps=50, use_highly_variable=True, svd_solver='arpack', random_state=SEED)
    sc.pp.neighbors(adata, n_neighbors=15, n_pcs=30, random_state=SEED)
    sc.tl.umap(adata, random_state=SEED)
    sc.tl.leiden(adata, resolution=0.6, flavor='igraph', n_iterations=2, directed=False, random_state=SEED, key_added='cluster_id')
    sc.tl.rank_genes_groups(adata, groupby='cluster_id', method='wilcoxon', use_raw=False, pts=True, n_genes=adata.n_vars)
    markers=[]
    for cl in adata.obs.cluster_id.cat.categories:
        df = sc.get.rank_genes_groups_df(adata, group=cl)
        df = df.rename(columns={'names':'gene','logfoldchanges':'logfoldchange','pvals_adj':'p_value_adj'})
        df.insert(0,'cluster_id',cl)
        markers.append(df[['cluster_id','gene','scores','logfoldchange','p_value_adj','pct_nz_group','pct_nz_reference']].rename(columns={'scores':'score'}))
    markers = pd.concat(markers, ignore_index=True)
    markers.to_csv(OUT/'cluster_markers.csv', index=False)
    stats = adata.obs.groupby('cluster_id',observed=True).agg(n_cells=('total_counts','size'),median_genes=('n_genes_by_counts','median'),median_umi=('total_counts','median'),median_mt=('pct_counts_mt','median'),median_doublet_score=('doublet_score','median'))
    stats.to_csv(WORK/'cluster_stats.csv')
    panel=['CD3D','CD3E','TRAC','IL7R','CCR7','LTB','CD4','CD8A','CD8B','GZMK','NKG7','GNLY','PRF1','KLRD1','FCGR3A','MS4A1','CD79A','CD79B','CD74','CD14','LYZ','S100A8','S100A9','MS4A7','LST1','FCER1A','CST3','CD1C','CLEC10A','PPBP','PF4','HBB','HBA1','MKI67']
    panel=[x for x in panel if x in adata.var_names]
    values = adata[:,panel].X.toarray() if sparse.issparse(adata.X) else adata[:,panel].X
    expr = pd.DataFrame(values, index=adata.obs_names, columns=panel)
    mean = expr.groupby(adata.obs.cluster_id,observed=True).mean()
    fraction = (expr>0).groupby(adata.obs.cluster_id,observed=True).mean()
    mean.to_csv(WORK/'panel_mean_log1p.csv'); fraction.to_csv(WORK/'panel_detection_fraction.csv')
    manifest = {'input_cells':input_cells, 'qc_passing_cells':qc_passing,'doublets_removed':doublets_removed,'retained_cells':adata.n_obs,'retained_genes':adata.n_vars,
        'seed':SEED,'source_url':'https://cf.10xgenomics.com/samples/cell-exp/1.1.0/pbmc3k/pbmc3k_filtered_gene_bc_matrices.tar.gz',
        'source_sha256':'847d6ebd9a1ec9a768f2be7e40ca42cbfe75ebeb6d76a4c24167041699dc28b5',
        'parameters':{'qc':'n_genes 200..2500; total_counts >=500; pct_counts_mt <10','gene_filter':'detected in >=3 retained cells','scrublet_expected_rate':0.06,'scrublet_threshold':None if scrub.threshold_ is None else float(scrub.threshold_),'scrublet_auto_threshold':True,'normalization_target':10000,'hvg':'seurat_v3 on raw counts, top 2000','pca_components':50,'neighbors':15,'neighbors_pcs':30,'leiden_resolution':0.6,'leiden_iterations':2,'leiden_flavor':'igraph'},
        'versions':{x:md.version(x) for x in ['scanpy','anndata','numpy','scipy','pandas','scrublet','leidenalg','umap-learn']},'python':sys.version.split()[0]}
    (WORK/'manifest.json').write_text(json.dumps(manifest,indent=2))
    adata.write_h5ad(WORK/'preannotation.h5ad',compression='gzip')
    print('manifest:',json.dumps(manifest,indent=2),flush=True)
    print('cluster stats:\n',stats.to_string(),flush=True)
    print('panel means:\n',mean.round(2).to_string(),flush=True)
    print('top significant markers per cluster:',flush=True)
    for cl in adata.obs.cluster_id.cat.categories:
        top=markers[(markers.cluster_id==cl)&(markers.logfoldchange>0.5)&(markers.p_value_adj<0.05)].head(15)
        print(cl, list(zip(top.gene, top.logfoldchange.round(1), top.p_value_adj.round(4))),flush=True)
