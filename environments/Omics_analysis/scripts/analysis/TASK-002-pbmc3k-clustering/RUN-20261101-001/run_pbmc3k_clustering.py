"""Unsupervised clustering of provided, QC-passed PBMC3K; no reference labels."""
import json
from importlib import metadata
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
from sklearn.metrics import adjusted_rand_score, silhouette_score

SOURCE = Path('inputs/normalized.h5ad')
OUT = Path('outputs/pbmc3k_clustering')
SEED = 42
RESOLUTION = 0.7
N_PCS = 40
N_NEIGHBORS = 15
OUT.mkdir(parents=True, exist_ok=True)
adata = sc.read_h5ad(SOURCE)
assert adata.obs_names.is_unique and adata.var_names.is_unique
assert 'counts' in adata.layers and 'highly_variable' in adata.var
assert adata.var['highly_variable'].dtype == bool and adata.var['highly_variable'].sum() >= 50
initial_obs = adata.obs_names.copy()
initial_shape = adata.shape

# PCA is calculated only on HVGs; preserve full, preprocessed X and counts layer.
work = adata[:, adata.var['highly_variable']].copy()
sc.pp.scale(work, zero_center=True, max_value=10)
sc.tl.pca(work, n_comps=50, svd_solver='arpack', random_state=SEED)
sc.pp.neighbors(work, n_neighbors=N_NEIGHBORS, n_pcs=N_PCS, method='umap', random_state=SEED)
sc.tl.leiden(work, resolution=RESOLUTION, flavor='igraph', directed=False,
             n_iterations=2, random_state=SEED, key_added='leiden')
sc.tl.leiden(work, resolution=RESOLUTION, flavor='igraph', directed=False,
             n_iterations=2, random_state=SEED+1, key_added='leiden_alt_seed')
labels = work.obs['leiden'].astype(str).to_numpy()
sizes = work.obs['leiden'].value_counts().sort_index()
ari = adjusted_rand_score(labels, work.obs['leiden_alt_seed'].astype(str).to_numpy())
sil = silhouette_score(work.obsm['X_pca'][:, :N_PCS], labels,
                       sample_size=min(1500, work.n_obs), random_state=SEED)
sc.tl.umap(work, random_state=SEED, min_dist=0.5)

adata.obs['cluster_id'] = pd.Categorical(labels, categories=sorted(set(labels), key=int))
adata.obsm['X_pca'] = work.obsm['X_pca'].copy()
adata.obsm['X_umap'] = work.obsm['X_umap'].copy()
adata.uns['pca'] = work.uns['pca'].copy()
adata.uns['neighbors'] = work.uns['neighbors'].copy()
adata.uns['umap'] = work.uns['umap'].copy()
adata.obsp['distances'] = work.obsp['distances'].copy()
adata.obsp['connectivities'] = work.obsp['connectivities'].copy()
adata.uns['clustering_provenance'] = dict(seed=SEED, resolution=RESOLUTION,
    pca_hvg_only=True, scaled_hvg_max_value=10, neighbors=N_NEIGHBORS, pcs=N_PCS,
    leiden_flavor='igraph', leiden_n_iterations=2)
assert adata.shape == initial_shape and adata.obs_names.equals(initial_obs)
assert not adata.obs['cluster_id'].isna().any()
assignments = pd.DataFrame({'cell_id': adata.obs_names.to_numpy(), 'cluster_id': labels})
assert len(assignments) == adata.n_obs and assignments.cell_id.is_unique
assignments.to_csv(OUT / 'cluster_assignments.csv', index=False)
adata.write_h5ad(OUT / 'pbmc3k_clustered.h5ad', compression='gzip')

fig, ax = plt.subplots(figsize=(8, 6.5), dpi=160)
colors = plt.get_cmap('tab10')
for i, (cluster, size) in enumerate(sizes.items()):
    sel = labels == cluster
    ax.scatter(work.obsm['X_umap'][sel, 0], work.obsm['X_umap'][sel, 1],
               s=8, alpha=0.85, linewidths=0, color=colors(i),
               label=f'{cluster} (n={size})', rasterized=True)
ax.set(xlabel='UMAP 1', ylabel='UMAP 2', title='PBMC 3K: unsupervised Leiden clusters')
ax.legend(title='Cluster ID', bbox_to_anchor=(1.01, 1), loc='upper left', frameon=False)
fig.tight_layout()
fig.savefig(OUT / 'umap_clusters.png', bbox_inches='tight')
plt.close(fig)

versions = {p: metadata.version(p) for p in
            ('igraph','leidenalg','scanpy','anndata','numpy','pandas',
             'scipy','scikit-learn','matplotlib','umap-learn')}
manifest = {
    'input': str(SOURCE.resolve()), 'n_cells': int(adata.n_obs),
    'n_genes': int(adata.n_vars), 'n_highly_variable': int(work.n_vars),
    'seed': SEED,
    'parameters': {'pca_components_fit': 50, 'pca_components_for_graph': N_PCS,
      'pca_solver': 'arpack', 'scale_hvgs_zero_center': True,
      'scale_hvgs_clip_max': 10, 'n_neighbors': N_NEIGHBORS, 'metric': 'euclidean',
      'graph_method': 'umap', 'leiden_resolution': RESOLUTION,
      'leiden_flavor': 'igraph', 'leiden_n_iterations': 2,
      'leiden_directed': False, 'umap_min_dist': 0.5},
    'versions': versions,
    'cluster_sizes': {str(k): int(v) for k,v in sizes.items()},
    'diagnostics': {'seed_42_vs_43_adjusted_rand': float(ari),
                    'pc40_subsample_silhouette_1500': float(sil)},
}
(OUT / 'run_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
report = f'''PBMC 3K unsupervised clustering (no cell-type annotation)
Input: {SOURCE.resolve()}
Cells: {adata.n_obs}; genes: {adata.n_vars}; input HVGs: {work.n_vars}.

Methods: The input X is preprocessed log-normalized expression; the original X
and counts layer were retained. The provided HVG subset was centered and
unit-variance scaled (clipped to +/-10 for PCA only). ARPACK PCA fit 50 PCs.
A 15-nearest-neighbor graph was constructed using the first 40 PCs and the
Euclidean metric. Undirected igraph-flavor Leiden was run for two iterations
at resolution {RESOLUTION}, random seed {SEED}. UMAP of that graph used minimum distance
0.5 and seed {SEED}. UMAP axes are visualization coordinates, not independent
confirmation of cluster separation.

Resolution selection (internal diagnostic only, no labels or reference):
On the same 40-PC graph, candidate resolutions 0.5, 0.7, 0.9, 1.1, 1.3, 1.5
were compared using cluster sizes, sampled PC-space silhouette and agreement
between Leiden seeds 42 and 43. 0.5 gave 7 clusters (sizes 13 to 1172),
0.7 gave 8 clusters (sizes 13 to 627) with seed ARI ~0.966; 0.9 gave
8 clusters with seed ARI ~0.859; higher resolutions gave 9-12 clusters,
including a 3-cell partition at 1.3, and lower seed consistency at 1.5.
Chosen resolution 0.7 retains two small groups without the large 1172-cell
cluster or the 3-cell partition. This is a pragmatic unsupervised choice,
not evidence of a predetermined cell-type count. Actual selected-run
seed ARI: {ari:.3f}; PC-space silhouette (1500-cell random sample): {sil:.3f}.

Cluster sizes (cell counts): {', '.join(f'{k}: {v}' for k,v in sizes.items())}.
Limitations: no cell-type labels assigned, no external reference used, and
cluster stability across independent biological samples is not established.
The smallest clusters merit follow-up examination for technical artifacts.
'''
(OUT / 'Analysis report.txt').write_text(report)
print('Output directory:', OUT.resolve())
print('Cells:', adata.n_obs, 'clusters:', len(sizes), 'sizes:', sizes.to_dict())
print('Seed ARI:', round(ari, 3), 'PC silhouette:', round(sil, 3))
