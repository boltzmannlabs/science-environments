"""Annotate user-provided clustered PBMC data with observed cluster marker evidence."""
from pathlib import Path
from importlib import metadata
import json
import os
import sys
import numpy as np
import pandas as pd
import scanpy as sc
from scipy import sparse

os.environ['MPLBACKEND'] = 'Agg'
ROOT = Path(os.environ.get('OMICS_WORKSPACE', '.'))
INPUT = Path(os.environ.get('OMICS_INPUT_FILE', ROOT / 'inputs/clustered.h5ad'))
OUT = Path(os.environ.get('OMICS_OUTPUT_DIR', ROOT / 'outputs/pbmc3k_annotation'))
OUT.mkdir(parents=True, exist_ok=True)
a = sc.read_h5ad(INPUT)
assert a.obs_names.is_unique and a.var_names.is_unique
assert 'cluster_id' in a.obs and 'counts' in a.layers
assert not a.obs['cluster_id'].isna().any()
# Status and label reflect the cluster-level evidence, not independent per-cell predictions.
notes = {
 '0': ('FCGR3A+ NK cells','resolved','NKG7;GNLY;GZMB;PRF1;KLRD1;FCGR3A;FGFBP2','Strong cytotoxic NK program: NKG7 100%, GNLY 94%, GZMB 98%, FCGR3A 86%; CD3D 11% and CD8A 9% disfavor a T-cell majority.'),
 '1': ('Naive-like B cells','resolved','CD79A;CD79B;MS4A1;TCL1A;FCER2','B-cell program: CD79A 94%, MS4A1 86%, TCL1A 63%, FCER2 enriched; CD27 detected only 11%. Naive-like denotes expression phenotype, not functional verification.'),
 '2': ('Platelets','resolved','PPBP;PF4;GP9;ITGA2B;TUBB1','PPBP and PF4 in 100%, GP9 92%, ITGA2B 85%; small n=13 and lower counts are consistent with platelet profiles. Residual leukocyte signal may reflect ambient RNA/aggregates.'),
 '3': ('XCL1+ NK-like cells','tentative','XCL1;XCL2;KLRC1;NKG7;GNLY','XCL1/XCL2 each 91%, KLRC1 64%, NKG7 100%, GNLY 77% favor an NK-like population; CD3E 59%, CD3D 36%, IL7R 55% conflict with a pure NK assignment. n=22; T/NK mixtures or doublets cannot be excluded.'),
 '4': ('GZMK+ T cells','resolved','CD3D;CD3E;GZMK;CCL5;NKG7;IL7R','CD3D 88%, CD3E 79%, GZMK 93%, CCL5 96%, NKG7 97% identify a GZMK+ T-cell population. CD8A 49%, CD8B 20% and SLC4A10 expression in a minority: CD8/MAIT-like subsets possible but not assigned to the entire cluster.'),
 '5': ('CD1C+ conventional dendritic cells','tentative','FCER1A;CLEC10A;CD1C;HLA-DRA;CD74;CST3','FCER1A 88%, CLEC10A 74%, CD1C 53%, HLA-DRA/CD74 100% favor CD1C+ conventional DC; LYZ 97%, LST1 91%, FCN1 68% are overlapping myeloid signals, CLEC4C occurs in 15%. n=34; mixed myeloid/dendritic states or doublets cannot be excluded.'),
 '6': ('IL7R+ T cells','resolved','CD3D;CD3E;IL7R;LTB;CCR7;TCF7','CD3D 87%, CD3E 77%, IL7R 66%, LTB 92% support T cells with a less cytotoxic IL7R+ phenotype; CCR7 36%, TCF7 37%, low GZMB 3%. CD4 only 10%, CD8B 17%: CD4/naive subtype is not assigned to all cells.'),
 '7': ('Cytotoxic CD8 T cells','resolved','CD3D;CD3E;CD8A;CD8B;CCL5;NKG7;GZMH','CD3D 91%, CD8A 54%, CD8B 49%, NKG7 99%, CCL5 100%, GZMH 70% support cytotoxic CD8 T cells; some NK-associated transcripts overlap, but CD3D is prevalent.'),
 '8': ('CD14+ monocytes','resolved','CD14;FCN1;S100A8;S100A9;LYZ;LST1','CD14 67%, FCN1 95%, S100A8 97%, S100A9 100%, LYZ 100%, LST1 96% support classical-like CD14+ monocytes; FCGR3A is low (13%).'),
 '9': ('FCGR3A+ monocytes','resolved','FCGR3A;MS4A7;LST1;LYZ;CDKN1C;HES4','FCGR3A 98%, MS4A7 80%, LST1 100%, LYZ 99%, CDKN1C 51%, HES4 61%; CD14 only 15%. Supports CD16+ / non-classical-like monocytes rather than NK cells, but a precise monocyte state is not established.'),
}
clusters=a.obs['cluster_id'].astype(str)
assert set(clusters.unique()) == set(notes), f'Missing/extraneous cluster label: {set(clusters.unique()) ^ set(notes)}'
rows=[]
for key in sorted(notes,key=int):
 label,status,markers,evidence=notes[key]
 assert set(markers.split(';')).issubset(set(a.var_names)), (key,markers)
 rows.append({'cluster_id':key,'cell_type':label,'annotation_status':status,'supporting_markers':markers,'evidence':evidence})
ann=pd.DataFrame(rows)
ann.to_csv(OUT/'cluster_annotation.csv',index=False)
assignments=pd.DataFrame({'cell_id':list(a.obs_names), 'cluster_id':clusters.tolist()})
assignments=assignments.merge(ann[['cluster_id','cell_type','annotation_status']],on='cluster_id',how='left',validate='many_to_one',sort=False)
assert assignments.cell_id.tolist()==list(a.obs_names)
assert assignments.cell_type.notna().all()
assignments.to_csv(OUT/'cluster_assignments.csv',index=False)

plot_genes=['CD3D','IL7R','CCR7','CD8A','CD8B','GZMK','NKG7','GNLY','GZMB','XCL1','KLRD1','CD79A','MS4A1','TCL1A','CD14','FCN1','S100A9','FCGR3A','MS4A7','FCER1A','CLEC10A','CD1C','PPBP','PF4']
assert set(plot_genes).issubset(set(a.var_names))
a.obs['cluster_display']=pd.Categorical(clusters, categories=sorted(notes,key=int),ordered=True)
import matplotlib
matplotlib.use('Agg',force=True)
dp=sc.pl.dotplot(a,plot_genes,groupby='cluster_display',use_raw=False,return_fig=True,show=False,figsize=(16,5), standard_scale='var')
dp.savefig(OUT/'marker_dotplot.png',dpi=160)

manifest={
 'input':str(INPUT), 'output_directory':str(OUT), 'seed':None,
 'parameters':{'differential_marker_method':'scanpy.tl.rank_genes_groups, Wilcoxon, tie_correct=True, cluster vs remainder, log-normalized X; BH-adjusted p-values',
               'marker_report_n_genes_per_cluster':75,'markers_reported':'DE-ranked markers plus targeted detection frequencies from counts',
               'assignment_granularity':'one manually reasoned label per input cluster, copied to all its member cells',
               'celltypist':'not used (no pretrained model required or downloaded)',
               'dotplot':'mean expression standardized per gene for display; dot size is detected fraction; not an embedding',
               'threshold_policy':'qualitative evaluation of joint lineage signatures and conflicting markers; no fixed marker-count threshold',
               'umap':'unavailable: no UMAP coordinates present in input',
               'input_counts_layer':'counts','expression_layer':'X','cluster_column':'cluster_id'},
 'n_cells':a.n_obs,'n_genes':a.n_vars,'cluster_sizes':{str(k):int(v) for k,v in clusters.value_counts().items()},
 'versions':{'python':sys.version.split()[0],**{n:metadata.version(n) for n in ['scanpy','anndata','numpy','pandas','scipy','matplotlib','h5py']}}
}
(OUT/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
report=[
 'PBMC 3K cluster annotation report',
 '',
 f'Input: {INPUT}',
 f'Cells: {a.n_obs}; genes: {a.n_vars}; clusters: {len(notes)}. Input object was not modified.',
 'Method: Read original AnnData; ranked cluster-vs-rest markers with Scanpy Wilcoxon on supplied log-normalized X (Benjamini-Hochberg adjustment). Reviewed top markers and targeted fractions detected from original counts. Applied joint PBMC lineage signatures and competing-marker checks; cluster IDs have no biological ordering. All cells inherit their cluster annotation. Dot plot displays expression/detection but not a UMAP.',
 'Evidence here is from the supplied dataset (differential_markers.csv and marker_dotplot.png), interpreted using general cell-marker knowledge; no reference/tutorial labels, external model, or hidden scoring material were used.',
 '',
 'Cluster annotations (fractions = cells with detected transcript within the cluster):'
]
for row in ann.itertuples(index=False):
 report += [f'Cluster {row.cluster_id} (n={(clusters==row.cluster_id).sum()}): {row.cell_type} [{row.annotation_status}]',
            f'  Supporting markers: {row.supporting_markers}', f'  Evidence / conflicts: {row.evidence}']
report += ['','Uncertainty and limitations:',
           '- Cell-type assignments are at cluster granularity; individual cells can be misclassified, including doublets and transitional phenotypes. Tentative clusters 3 and 5 contain conflicting signatures; they are not claimed to be purified subsets.',
           '- Marker enrichment in the same clustering dataset is descriptive, not independent validation. Small cluster sizes, dropout, ambient RNA and possible doublets affect interpretation; no experimental confirmation is provided.',
           '- No sample/donor covariates, doublet scores, reference model predictions or UMAP coordinates were supplied. The dot plot is not a cell-embedding plot; no cell-level model was run.',
           '- Wilcoxon tests treat cells as units and may produce extremely small adjusted p-values (including numerical underflow to 0); this is not evidence of independent biological replication. Runtime warnings for zero-variance genes occurred; interpretation uses robust marker combinations and detection proportions, not undefined gene scores.',
           '- The platelet cluster has only 13 profiles and might include platelet-containing droplets; the label describes the dominant transcript signature rather than confirmed intact cells.',
           '']
(OUT/'Analysis report.txt').write_text('\n'.join(report))
# Read back exact required outputs, independent of in-memory tables.
check=pd.read_csv(OUT/'cluster_assignments.csv',dtype={'cell_id':str,'cluster_id':str})
check_cluster=pd.read_csv(OUT/'cluster_annotation.csv',dtype={'cluster_id':str})
assert check.shape==(a.n_obs,4) and check.cell_id.tolist()==list(a.obs_names)
assert check.cluster_id.tolist()==clusters.tolist()
assert len(check_cluster)==len(notes) and set(check_cluster.cluster_id)==set(notes)
assert check.annotation_status.isin(['resolved','tentative','unresolved']).all()
assert check.groupby('cluster_id').cell_type.nunique().eq(1).all()
assert all((OUT/f).is_file() and (OUT/f).stat().st_size>0 for f in ['cluster_assignments.csv','cluster_annotation.csv','Analysis report.txt','run_manifest.json','differential_markers.csv','marker_dotplot.png'])
print('VERIFIED',len(check),'cells',len(check_cluster),'clusters; statuses',check.annotation_status.value_counts().to_dict())
print('LABELS',check_cluster[['cluster_id','cell_type','annotation_status']].to_string(index=False))
print('OUTPUT',OUT)
