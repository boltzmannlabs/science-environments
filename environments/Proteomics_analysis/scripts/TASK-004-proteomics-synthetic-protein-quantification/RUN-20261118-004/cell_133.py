# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004")))

_PROTEOMICS_OUTPUT.mkdir(parents=True, exist_ok=True)
import pandas as pd
import numpy as np
from collections import defaultdict
import json

df = pd.read_csv(str(_PROTEOMICS_INPUT))
samp_cols = ['Control_Rep1','Control_Rep2','Control_Rep3','Treated_Rep1','Treated_Rep2','Treated_Rep3']
proteins_col = df['Proteins'].astype(str)
single = df[proteins_col.str.contains(';') == False].copy()
single['protein'] = single['Proteins']
log = np.log2(single[samp_cols].values)
prot_ids = single['protein'].values
by_prot = defaultdict(list)
for idx, p in enumerate(prot_ids):
    by_prot[p].append(idx)

results = {}
for p, idxs in by_prot.items():
    X = log[idxs]
    row = []
    for s in range(6):
        vals = X[:, s]
        vals = vals[~np.isnan(vals)]
        if len(vals) > 0:
            row.append(np.median(vals))
        else:
            row.append(np.nan)
    arr = np.array(row)
    if np.any(np.isnan(arr)):
        med = np.nanmedian(arr)
        arr = np.where(np.isnan(arr), med, arr)
    results[p] = arr

mat = np.array([results[p] for p in sorted(results.keys())])
out = pd.DataFrame(mat, columns=samp_cols)
out.insert(0, 'protein_id', sorted(results.keys()))
out = out.reset_index(drop=True)

# check
print("shape:", out.shape)
print("any NaN:", out[samp_cols].isna().any().any())
print(out.head(3))

out.to_csv(str(_PROTEOMICS_OUTPUT / "protein_matrix_log2.csv"), index=False)

manifest = {
    "total_peptides": int(len(df)),
    "unique_peptides": int((proteins_col.str.contains(';') == False).sum()),
    "shared_peptides": int((proteins_col.str.contains(';') == True).sum()),
    "quantified_proteins": int(len(out)),
    "quantification_method": "For each protein and each sample, the protein log2 abundance is the median of the log2-transformed intensities of all peptides uniquely matched to that protein. Peptides not observed in a sample (missing intensity) are naturally excluded from that sample's median; if no peptide is observed for a protein in a sample, the value is imputed with the protein's median across its observed samples.",
    "shared_peptide_handling": "Excluded: peptides whose Proteins field listed more than one protein ID (semicolon-separated) were not assigned to any single protein and were omitted from quantification."
}
with open(str(_PROTEOMICS_OUTPUT / "run_manifest.json"),'w') as f:
    json.dump(manifest, f, indent=2)
print("saved both files")
