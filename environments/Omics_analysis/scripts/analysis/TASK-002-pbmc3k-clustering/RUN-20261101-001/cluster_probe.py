import numpy as np
import scanpy as sc
from sklearn.metrics import silhouette_score, adjusted_rand_score

src = 'inputs/normalized.h5ad'
a = sc.read_h5ad(src)
assert a.obs_names.is_unique and a.var_names.is_unique
assert a.var['highly_variable'].dtype == bool and a.var['highly_variable'].sum() == 2000
print('input shape:', a.shape, 'HVG:', a.var['highly_variable'].sum(), flush=True)
b = a[:, a.var['highly_variable']].copy()
sc.pp.scale(b, zero_center=True, max_value=10)
sc.tl.pca(b, n_comps=50, svd_solver='arpack', random_state=42)
print('PCA cumulative variance at PCs 20,30,40,50:', np.cumsum(b.uns['pca']['variance_ratio'])[[19,29,39,49]], flush=True)
sc.pp.neighbors(b, n_neighbors=15, n_pcs=40, method='umap', random_state=42)
for resolution in [0.5, 0.7, 0.9, 1.1, 1.3, 1.5]:
    labels = []
    for seed in [42, 43]:
        key=f'leiden_{resolution}_{seed}'
        sc.tl.leiden(b, resolution=resolution, key_added=key, flavor='igraph', n_iterations=2, directed=False, random_state=seed)
        labels.append(b.obs[key].astype(str).to_numpy())
    sizes = sorted(b.obs[f'leiden_{resolution}_42'].value_counts().tolist())
    sil=silhouette_score(b.obsm['X_pca'][:,:40],labels[0],sample_size=min(1500,b.n_obs),random_state=42)
    print(f'resolution={resolution} clusters={len(sizes)} sizes={sizes} silhouette={sil:.3f} seed_ARI={adjusted_rand_score(*labels):.3f}',flush=True)
