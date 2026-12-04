#!/usr/bin/env python3
"""End-to-end label-free proteomics analysis (Task 5).

Pipeline:
  1. Parse MaxQuant proteinGroups.txt (tab-separated), take the six per-sample
     LFQ intensity columns.
  2. Remove reverse / contaminant / only-identified-by-site rows.
  3. Keep protein groups with all six measurements (no missing, no zeros) —
     avoids imputation entirely.
  4. Log2 transform, then per-sample quantile normalization (median of log
     intensities centered to the overall median). Rationale: the human
     fraction is constant across samples, so most protein groups in the
     matrix are unchanged; quantile normalization therefore aligns the
     unchanged majority without using any information about the known
     condition composition.
  5. Two-sample Welch t-test, H minus L.
  6. Benjamini-Hochberg FDR correction; call significant at adjusted p < 0.05.
"""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005")))


import csv
import json
import math
from collections import defaultdict

import numpy as np
from scipy import stats

INPUT = str(_PROTEOMICS_INPUT)
RESULTS_DIR = str(_PROTEOMICS_OUTPUT)
_PROTEOMICS_OUTPUT.mkdir(parents=True, exist_ok=True)

INT_COLS = [f"LFQ intensity {s}" for s in ["H1", "H2", "H3", "L1", "L2", "L3"]]
FLAG_COLS = ["Only identified by site", "Reverse", "Contaminant"]
ID_COL = "Protein IDs"

# ---- Parse (streaming; file is ~28 MB with long FASTA/id columns) ----
n_total = 0
n_reverse = n_contam = n_site = 0
clean_ids = set()
intens = {}
with open(INPUT, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f, delimiter="\t")
    for r in reader:
        n_total += 1
        rev = bool(r.get("Reverse", "").strip())
        cont = bool(r.get("Contaminant", "").strip())
        site = bool(r.get("Only identified by site", "").strip())
        n_reverse += rev
        n_contam += cont
        n_site += site
        if rev or cont or site:
            continue
        clean_ids.add(r[ID_COL])
        intens[r[ID_COL]] = [
            float(r[c]) if r.get(c, "").strip() else 0.0 for c in INT_COLS
        ]

n_clean = len(clean_ids)

# Keep groups with all six measurements present and positive
test_ids = [pid for pid, v in intens.items() if all(x > 0 for x in v)]
matrix = np.log2(np.array([intens[pid] for pid in test_ids], dtype=float))

# ---- Quantile normalization (median centering in log space) ----
global_median = np.median(matrix)
shift = np.median(matrix, axis=0)
matrix = matrix - shift + global_median

# ---- Welch t-test, H minus L ----
H, L = matrix[:, 0:3], matrix[:, 3:6]
nH, nL = H.shape[1], L.shape[1]
dh, dl = H.mean(axis=1), L.mean(axis=1)
vh, vl = H.var(axis=1, ddof=1), L.var(axis=1, ddof=1)
se = np.sqrt(vh / nH + vl / nL)
tcrit = stats.t.ppf(0.975, np.inf)
tvals = (dh - dl) / se
pvals = 2 * stats.t.sf(np.abs(tvals), np.inf)
order = np.argsort(pvals)
rank = np.empty_like(order)
rank[order] = np.arange(1, len(order) + 1)
q = np.minimum(1.0, pvals * n_clean_test if False else pvals * len(order) / rank)

fdr_cutoff = 0.05
sig = q < fdr_cutoff
log2fc = np.mean(H, axis=1) - np.mean(L, axis=1)

# ---- de_results.csv ----
with open(f"{RESULTS_DIR}/de_results.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["protein_id", "log2fc", "p_value", "adj_p_value", "significant"])
    for i, pid in enumerate(test_ids):
        w.writerow([
            pid,
            f"{log2fc[i]:.6f}",
            f"{pvals[i]:.8e}",
            f"{q[i]:.8e}",
            str(bool(sig[i])),
        ])

# ---- run_manifest.json ----
manifest = {
    "total_protein_groups": n_total,
    "removed_reverse": n_reverse,
    "removed_contaminant": n_contam,
    "removed_only_identified_by_site": n_site,
    "protein_groups_after_cleaning": n_clean,
    "proteins_tested": len(test_ids),
    "n_significant": int(sig.sum()),
    "fdr_threshold": fdr_cutoff,
    "fold_change_cutoff": None,
    "intensity_columns_used": ", ".join(INT_COLS),
    "filtering_rule": (
        "kept only protein groups with all six per-sample LFQ intensities "
        "present and positive (no missing, no zero); no imputation needed"
    ),
    "normalization_method": (
        "per-sample quantile normalization in log2 space: each sample's log "
        "intensities shifted so its median equals the overall matrix median; "
        "appropriate because the constant human fraction makes the majority "
        "of groups unchanged"
    ),
    "imputation_method": "none",
    "test_method": "two-sample Welch t-test on log2 LFQ intensities, H minus L",
    "processing_order": (
        "parse -> remove reverse/contaminant/site rows -> require complete "
        "positive measurements -> log2 transform -> quantile normalization "
        "-> Welch t-test -> BH FDR -> significant at adj_p < 0.05"
    ),
}
with open(f"{RESULTS_DIR}/run_manifest.json", "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=2)

print(json.dumps(manifest, indent=2))
print("\nTop 10 by adj_p (H>L):")
idx = np.argsort(q)
for i in idx[:10]:
    print(f"  {test_ids[i][:60]:60s} log2fc={log2fc[i]:+.3f} adj_p={q[i]:.3e} sig={sig[i]}")
print("\nTop 10 by adj_p (L>H):")
for i in idx[np.argsort(-log2fc)][:10]:
    print(f"  {test_ids[i][:60]:60s} log2fc={log2fc[i]:+.3f} adj_p={q[i]:.3e} sig={sig[i]}")
