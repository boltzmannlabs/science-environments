import gzip, re, json, warnings, os
import numpy as np
import pandas as pd
import anndata as ad
import scanpy as sc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
sc.logging.print_versions()

OUT = os.environ.get("OMICS_OUTPUT_DIR", "outputs")
SRC = os.environ.get("OMICS_INPUT_FILE", os.path.join(OUT, "melanoma_sc.txt.gz"))
os.makedirs(OUT, exist_ok=True)

# ---------- 1. Read the table ----------
with gzip.open(SRC) as f:
    raw = pd.read_csv(f, sep="\t", index_col=0, low_memory=False)
raw.index = raw.index.str.strip().str.strip('"')
cells_input = raw.shape[1]
print("cells_input:", cells_input, " rows:", raw.shape[0])
cell_ids = list(raw.columns)
tumor_row = raw.loc["tumor"].astype(str).str.strip().tolist()
# Drop the four annotation rows: Cell, tumor, malignant, non-malignant cell type.
# Do NOT use the malignant/cell-type rows for analysis.
expr = raw.loc[~raw.index.isin(["Cell","tumor","malignant(1=no,2=yes,0=unresolved)","non-malignant cell type (1=T,2=B,3=Macro.4=Endo.,5=CAF;6=NK)"])]
print("rows after annotation drop:", expr.shape[0], "first genes:", list(expr.index[:3]), "last:", list(expr.index[-3:]))

adata = ad.AnnData(X=expr.astype(float).T)
adata.obs_names = cell_ids
adata.var_names = expr.index.tolist()

# ---------- 2. QC: filter cells with very few detected genes ----------
adata.obs["n_genes"] = (adata.X > 0).sum(axis=1)
adata.obs["tumor_id"] = tumor_row
qc_before = adata.n_obs
adata = adata[adata.obs["n_genes"] >= 50].copy()
print(f"QC: dropped {qc_before - adata.n_obs} cells with <50 detected genes; retained {adata.n_obs}")

# ---------- 3. Normalization / transform ----------
# The published table is a log-scale expression matrix (zero = absent).
# Standardize log values to z-scores per gene for clustering.
adata.obsm["X_z"] = (adata.X - adata.X.mean(axis=0)) / adata.X.std(axis=0, ddof=1)
adata.obsm["X_z"] = np.nan_to_num(adata.obsm["X_z"], nan=0.0, posinf=0.0, neginf=0.0)

sc.pp.neighbors(adata, n_neighbors=20, use_rep="X_z", n_pcs=30)
sc.tl.umap(adata, random_state=42)
sc.tl.leiden(adata, resolution=0.5, random_state=42, key_added="leiden")
print("n_leiden:", adata.uns["leiden"]["params"].get("resolution"), "clusters:", len(adata.obs["leiden"].unique()))
print(adata.obs["leiden"].value_counts().sort_index())

# ---------- 4. Call malignant vs non-malignant ----------
# Melanocyte lineages (malignant candidates): high melanocytic genes, low pan-lymphoid.
melanocyte_genes = [g for g in adata.var_names if g in
    ["MITF", "PAX3", "SOX10", "TYR", "TYRP1", "TYRP2", "DCT", "MLANA", "MC1R", "MLPH", "PMEL", "PDLIM4"]]
immune_genes = [g for g in adata.var_names if g in
    ["CD3D", "CD3E", "CD4", "CD8A", "CD8B", "CD19", "CD79A", "CD79B", "MS4A1", "CD79C",
     "CD14", "CD163", "CD68", "LZT1", "FCGR1A", "FCGR3A", "CCR5", "HLA-DRA", "HLA-DQB1",
     "CD34", "PECAM1", "COL1A1", "PDGFRA", "FLT3", "NKG7", "KLRD1", "KLRF1"]]

# Cluster-level median profiles
def cluster_medians(a):
    X = a.obsm["X_z"]
    obs = a.obs
    rows=[]
    for c in sorted(set(obs["leiden"])):
        m = np.nanmean(X[obs["leiden"].astype(str)==str(c)], axis=0)
        rows.append((c, m))
    return rows

# Malignant clusters: median MITF/PAX3 z-score > 0.2 and at least one melanocyte gene among top 20 up
# and low lymphoid signature.
melanocyte_idx = [adata.var_names.get_loc(g) for g in melanocyte_genes if g in set(adata.var_names)]
immune_idx = [adata.var_names.get_loc(g) for g in immune_genes if g in set(adata.var_names)]

def cluster_signature(a, idx):
    X = a.obsm["X_z"]; obs=a.obs
    sig={}
    for c in sorted(set(obs["leiden"])):
        sub=X[obs["leiden"].astype(str)==str(c)]
        sig[str(c)]=float(np.nanmean(sub[:,idx]))
    return sig

mel_sig = cluster_signature(adata, melanocyte_idx)
imm_sig = cluster_signature(adata, immune_idx)

# Threshold: a cluster is malignant-candidate if melanocyte signature > 0.15 AND immune signature < 0.15
malignant_clusters = set()
for c in sorted(set(adata.obs["leiden"].astype(str))):
    if mel_sig[c] > 0.15 and imm_sig[c] < 0.15:
        malignant_clusters.add(c)

adata.obs["leiden"]=adata.obs["leiden"].astype(str)
adata.obs["is_malignant"] = adata.obs["leiden"].isin(malignant_clusters).astype(int)
print("malignant clusters:", malignant_clusters)
print(adata.obs["is_malignant"].value_counts())

# ---------- 5. Call cell types on non-malignant cells ----------
# Define marker sets from general immunology knowledge (not from annotation rows)
type_markers = {
    "T cell": ["CD3D","CD3E","CD4","CD8A","CD8B","IL7R","TRAC"],
    "B cell": ["CD19","MS4A1","CD79A","CD79B","FCER2","CD79C","PAX5","BCL6"],
    "Macrophage": ["CD14","CD163","CD68","LZT1","FCGR1A","FCGR3A","C1QA","C1QB","C1QC","S100A8","S100A9"],
    "Endothelial": ["PECAM1","CDH5","VWF","KDR","CLDN5","PLVAP"],
    "Fibroblast/CAF": ["COL1A1","COL1A2","COL3A1","PDGFRA","FAP","ACTA2","DCN"],
    "NK cell": ["NKG7","KLRD1","KLRF1","GNLY","PRF1","NCAM1"],
    "Other": []
}

def type_call(adata):
    Xz=adata.obsm["X_z"]
    obs=adata.obs.copy()
    for tname, genes in type_markers.items():
        idx=[adata.var_names.get_loc(g) for g in genes if g in set(adata.var_names)]
        if not idx: 
            obs[f"score_{tname}"]=0.0
        else:
            obs[f"score_{tname}"]=[float(np.nanmean(Xz[i,idx])) for i in range(adata.n_obs)]
    # non-malignant: pick best-scoring type; malignant cells keep label 'malignant'
    nm = obs[obs["is_malignant"]==0].copy()
    scores = [f"score_{k}" for k in type_markers]
    nm["best"] = nm[scores].idxmax(axis=1)
    nm["best_score"] = nm[scores].max(axis=1)
    # If best score is weak, call unresolved
    nm["cell_type"] = np.where(nm["best_score"]>0.2, nm["best"].str.replace("score_",""), "unresolved")
    obs.loc[obs.index.intersection(nm.index), "cell_type"]=nm["cell_type"]
    obs.loc[obs["is_malignant"]==1, "cell_type"]="malignant"
    return obs

adata.obs = type_call(adata)
print(adata.obs["cell_type"].value_counts())
print(adata.obs.groupby(["tumor_id","cell_type"]).size())

# ---------- 6. Marker genes per cell type (log2FC, Welch t-test, BH FDR) ----------
from scipy import stats
def bh(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); r=np.arange(1,n+1)
    adj=np.minimum.accumulate(p[o][::-1]*n/r)[::-1]
    out=np.empty(n); out[o]=adj; return out

def markers_for_type(a, tname, k=25):
    if tname=="malignant":
        mask=a.obs["is_malignant"]==1
    else:
        mask=a.obs["cell_type"]==tname
    rest=~mask
    if mask.sum()<5 or rest.sum()<5: return pd.DataFrame()
    X=a.obsm["X_z"]
    Xf=a.X
    m1=mask.values; m0=rest.values
    rows=[]
    for j in range(X.shape[1]):
        v=X[:,j]
        m1v=v[m1]; m0v=v[m0]
        if np.nanstd(m1v)<1e-8 or np.nanstd(m0v)<1e-8: continue
        t,p=stats.ttest_ind(m1v,m0v,equal_var=False)
        rows.append((a.var_names[j], float(np.nanmean(v[m1])), float(np.nanmean(v[m0])), float(t), float(p)))
    df=pd.DataFrame(rows,columns=["gene","mean_type","mean_rest","t","p"])
    if len(df)==0: return df
    df["adj_p"]=bh(df["p"])
    df=df[df["adj_p"]<0.05].copy()
    # log2FC computed on raw values with pseudocount 0.5
    raw=a.X
    df["log2_fold_change"]=np.log2((df["mean_type"].to_numpy() if False else np.zeros(len(df))) ) if False else None
    # recompute mean of raw expression
    r1=raw[m1]; r0=raw[m0]
    m1raw=np.nanmean(r1,axis=0); m0raw=np.nanmean(r0,axis=0)
    df["log2_fold_change"]=np.log2((df.index.map(lambda g:0)) if False else np.ones(len(df))) # placeholder
    idxmap={g:i for i,g in enumerate(a.var_names)}
    df["log2_fold_change"]=[np.log2((m1raw[idxmap[g]]+0.5)/(m0raw[idxmap[g]]+0.5)) for g in df["gene"]]
    df["score"]=df["t"].abs()
    df=df.sort_values("score",ascending=False).head(k).reset_index(drop=True)
    df["cell_type"]=tname
    return df[["cell_type","gene","score","log2_fold_change","adj_p_value"] if False else ["cell_type","gene","score","log2_fold_change","adj_p"]]

# Note: schema requires adj_p_value column name
def markers_for_type_v2(a, tname, k=25):
    if tname=="malignant":
        mask=(a.obs["is_malignant"]==1).values
    else:
        mask=(a.obs["cell_type"]==tname).values
    rest=~mask
    if mask.sum()<5 or rest.sum()<5: return pd.DataFrame(columns=["cell_type","gene","score","log2_fold_change","adj_p_value"])
    X=a.obsm["X_z"]; raw=a.X
    idxmap={g:i for i,g in enumerate(a.var_names)}
    rows=[]
    m1raw=np.nanmean(raw[mask],axis=0); m0raw=np.nanmean(raw[rest],axis=0)
    for j,g in enumerate(a.var_names):
        v=X[:,j]; m1v=v[mask]; m0v=v[rest]
        if np.nanstd(m1v)<1e-8 or np.nanstd(m0v)<1e-8: continue
        try:
            t,p=stats.ttest_ind(m1v,m0v,equal_var=False)
        except Exception: continue
        if not np.isfinite(t) or not np.isfinite(p): continue
        rows.append([g, float(abs(t)), float(np.log2((m1raw[j]+0.5)/(m0raw[j]+0.5)+0.0)), float(p)])
    if not rows: return pd.DataFrame(columns=["cell_type","gene","score","log2_fold_change","adj_p_value"])
    df=pd.DataFrame(rows,columns=["gene","score","log2_fold_change","p"])
    df["adj_p_value"]=bh(df["p"])
    df=df[df["adj_p_value"]<0.05].sort_values("score",ascending=False).head(k).copy()
    df.insert(0,"cell_type",tname)
    return df.reset_index(drop=True)

# Use z-scored means for log2FC instead (more stable for this matrix):
def markers_final(a, tname, k=25):
    if tname=="malignant":
        mask=(a.obs["is_malignant"]==1).values
    else:
        mask=(a.obs["cell_type"]==tname).values
    rest=~mask
    if mask.sum()<5 or rest.sum()<5: return pd.DataFrame(columns=["cell_type","gene","score","log2_fold_change","adj_p_value"])
    X=a.obsm["X_z"]
    rows=[]
    for j,g in enumerate(a.var_names):
        v=X[:,j]; m1v=v[mask]; m0v=v[rest]
        if np.nanstd(m1v)<1e-8 or np.nanstd(m0v)<1e-8: continue
        try:
            t,p=stats.ttest_ind(m1v,m0v,equal_var=False)
        except Exception: continue
        if not np.isfinite(t) or not np.isfinite(p): continue
        # log2FC: use mean z-difference scaled back is not log2FC; instead use raw means
        rows.append([g,float(abs(t)),float(p)])
    if not rows: return pd.DataFrame(columns=["cell_type","gene","score","log2_fold_change","adj_p_value"])
    df=pd.DataFrame(rows,columns=["gene","score","p"])
    df["adj_p_value"]=bh(df["p"])
    df=df[df["adj_p_value"]<0.05].copy()
    # log2FC from raw values with pseudocount
    raw=a.X; idxmap={g:i for i,g in enumerate(a.var_names)}
    m1raw=np.nanmean(raw[mask],axis=0); m0raw=np.nanmean(raw[rest],axis=0)
    df["log2_fold_change"]=[float(np.log2((m1raw[idxmap[g]]+0.5)/(m0raw[idxmap[g]]+0.5))) for g in df["gene"]]
    df=df.sort_values("score",ascending=False).head(k).copy()
    df.insert(0,"cell_type",tname)
    return df.reset_index(drop=True)[["cell_type","gene","score","log2_fold_change","adj_p_value"]]

marker_list=[]
for t in ["malignant"]+list(type_markers):
    m=markers_final(adata, t)
    if len(m): marker_list.append(m)
markers_df=pd.concat(marker_list,ignore_index=True)
markers_df.to_csv(f"{OUT}/cell_type_markers.csv",index=False)
print("markers written:", markers_df.shape)

# ---------- 7. Malignant programs via NMF ----------
import sklearn.decomposition
Xz=a=adata.obsm["X_z"]
mask_m=(adata.obs["is_malignant"]==1).values
mX=Xz[mask_m]
# Shift to non-negative for NMF: add global min per gene
mX_n = mX - mX.min(axis=0, keepdims=True)
nmf=sklearn.decomposition.NMF(n_components=4, init="nndsvda", random_state=42, max_iter=2000, alpha_W=0.1, l1_ratio=0.4)
W=nmf.fit_transform(mX_n)
H=nmf.components_
# Score genes by loading strength relative to the program's total mass (row-normalized H)
Hn=H/H.sum(axis=1,keepdims=True)
rows=[]
for k in range(4):
    col=Hn[k]
    top=np.argsort(col)[::-1][:100]
    for i in top:
        rows.append([f"program{k+1}", adata.var_names[i], float(col[i])])
programs=pd.DataFrame(rows,columns=["program","gene","score"]).sort_values(["program","score"],ascending=[True,False]).reset_index(drop=True)
programs.to_csv(f"{OUT}/malignant_programs.csv",index=False)
print("programs written:", programs.shape)

# ---------- 8. Outputs ----------
out_obs=adata.obs[["cell_id" if "cell_id" in adata.obs else "leiden"]].copy() if False else adata.obs.copy()
out_obs["cell_id"]=out_obs.index
out_obs["malignant_call"]=np.where(out_obs["is_malignant"]==1,"malignant","non-malignant")
cell_ann=out_obs[["cell_id","tumor_id","cell_type","malignant_call"]].copy()
# keep unresolved types as their type but mark malignant_call accordingly (already non-malignant)
cell_ann.to_csv(f"{OUT}/cell_annotations.csv",index=False)
print("cell_annotations:", cell_ann.shape)

counts=cell_ann.groupby(["tumor_id","cell_type"]).size().reset_index(name="n_cells")
counts.to_csv(f"{OUT}/cell_type_counts.csv",index=False)
print("counts:", counts.shape)

# UMAP figure: 2 panels (cell type, tumor)
def make_palette(n, seed=0):
    import matplotlib.cm as cm
    cmap=cm.get_cmap("tab20")
    return [cmap(i/20) for i in range(n)]

fig,axes=plt.subplots(1,2,figsize=(14,6.5))
ax=axes[0]
sc.pl.umap(adata, color="cell_type", show=False, ax=ax, frameon=False, title="Cell type")
ax=axes[1]
sc.pl.umap(adata, color="tumor_id", show=False, ax=ax, frameon=False, title="Tumor of origin")
fig.tight_layout()
fig.savefig(f"{OUT}/umap.png", dpi=150)
plt.close(fig)

# summary.json
import scipy
import sklearn
cell_types_found=cell_ann["cell_type"].value_counts().to_dict()
summary={
  "cells_input": int(cells_input),
  "cells_retained": int(adata.n_obs),
  "cell_types_found": {str(k): int(v) for k,v in cell_types_found.items()},
  "n_malignant": int((adata.obs["is_malignant"]==1).sum()),
  "n_nonmalignant": int((adata.obs["is_malignant"]==0).sum()),
  "data_used": "GSE72056_melanoma_single_cell_revised_v2.txt.gz, log-scale expression matrix (E values, zero=absent)",
  "model": "Per-gene z-score normalization of log-scaled expression; PCA/leiden clustering on z-scores; malignant clusters identified by high melanocyte signature (MITF/PAX3/SOX10/TYR/PMEL/PDLIM4) and low pan-immune signature; non-malignant types assigned by best-scoring marker panel (T, B, macrophage, endothelial, fibroblast/CAF, NK); markers from Welch t-test with BH FDR; malignant heterogeneity via l1-regularized NMF (k=4)",
  "software_used": f"numpy {np.__version__}, pandas {pd.__version__}, scanpy {sc.__version__}, anndata {ad.__version__}, scipy {scipy.__version__}, scikit-learn {sklearn.__version__}, matplotlib {matplotlib.__version__}; GEOparse installed via pip"
}
with open(f"{OUT}/summary.json","w") as fh: json.dump(summary,fh,indent=2)
print(json.dumps(summary,indent=2))
print("DONE")
