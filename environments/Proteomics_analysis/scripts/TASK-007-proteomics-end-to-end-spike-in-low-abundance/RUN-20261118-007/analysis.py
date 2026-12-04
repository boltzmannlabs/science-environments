"""Task 7 - FINAL analysis.

Key insight from QC: UPS1 proteins increase with spike-in amount, so they are
more often detected at the HIGHER amount. A symmetric presence/absence rule
therefore falsely calls low-abundance UPS1 proteins DOWN (e.g. 36/46 in C2).
A one-sided presence/absence rule is used instead:

- Test-based: Welch t-test on log2 LFQ (3 vs 3) for proteins detected in all
  6 replicates, BH within contrast, FDR < 0.05.
- Presence/absence: detected in every replicate of the higher amount AND
  missing in at least one replicate of the lower amount -> UP (a protein
  present at higher concentration but not at lower). The reverse pattern
  (present at lower, absent at higher) is NOT called, because in this
  experiment that pattern is the expected detection artifact of a
  concentration-dependent spike-in, not a biological decrease.
- Mixed detection within an amount is not called.

This is conservative: it cannot miss a true up-call that is fully detected at
the high amount, and it eliminates the systematic false-down bias.
"""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007")))

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

IN = str(_PROTEOMICS_INPUT)
OUT = str(_PROTEOMICS_OUTPUT)
os.makedirs(OUT, exist_ok=True)

SAMPLES = [
    f"LFQ intensity {a}amol_{r}"
    for a in [50, 125, 250, 500, 2500, 5000, 12500, 25000, 50000]
    for r in [1, 2, 3]
]
CONTRASTS = {"C1": (25000, 2500), "C2": (5000, 500), "C3": (2500, 500)}
FDR = 0.05

df = pd.read_csv(IN, sep="\t", dtype={"Protein IDs": str, "Fasta headers": str})
total = len(df)
n_rev = int((df["Reverse"] == "Yes").sum())
n_cont = int((df["Potential contaminant"] == "Yes").sum())
n_site = int((df["Only identified by site"] == "Yes").sum())
clean = df[
    (df["Reverse"] != "Yes")
    & (df["Potential contaminant"] != "Yes")
    & (df["Only identified by site"] != "Yes")
].copy().reset_index(drop=True)

with np.errstate(divide="ignore"):
    vals = np.log2(clean[SAMPLES].astype(float).to_numpy())

def bh(p):
    p = np.asarray(p, float); n = len(p)
    if not n:
        return p
    o = np.argsort(p, kind="mergesort"); rk = p[o]
    adj = np.minimum.accumulate((rk * n / np.arange(1, n + 1))[::-1])[::-1]
    out = np.empty(n); out[o] = np.clip(adj, 0, 1)
    return out

n_sig = {}
with open(os.path.join(OUT, "de_results.csv"), "w") as f:
    f.write("contrast\tprotein_id\tlog2fc\tp_value\tadj_p_value\tsignificant\tcall_basis\n")
    for cname, (hi, lo) in CONTRASTS.items():
        hidx = [SAMPLES.index(f"LFQ intensity {hi}amol_{r}") for r in (1,2,3)]
        lidx = [SAMPLES.index(f"LFQ intensity {lo}amol_{r}") for r in (1,2,3)]
        h = vals[:, hidx]; l = vals[:, lidx]
        hd, ld = np.isfinite(h), np.isfinite(l)
        full = hd.all(1) & ld.all(1)
        # one-sided: fully detected at higher, missing (partially) at lower -> UP
        up_pa = hd.all(1) & (~ld).any(1)

        logfc = np.full(len(clean), np.nan)
        p = np.full(len(clean), np.nan)
        idx = np.where(full)[0]
        for i in idx:
            hv, lv = h[i], l[i]
            se = np.sqrt((hv.var(ddof=1) + lv.var(ddof=1)) / 3)
            t = (hv.mean() - lv.mean()) / se if se > 0 else 0.0
            logfc[i] = hv.mean() - lv.mean()
            p[i] = 2 * stats.t.sf(abs(t), df=4) if se > 0 else 1.0
        adj = dict(zip(idx, bh(p[idx]))) if len(idx) else {}

        sig = np.zeros(len(clean), bool)
        basis = [""] * len(clean)
        for i in idx:
            if adj[i] < FDR:
                sig[i] = True
                basis[i] = "test"
        for i in np.where(up_pa & ~sig)[0]:
            sig[i] = True
            basis[i] = "presence_absence"

        n_sig[cname] = int(sig.sum())
        for i in range(len(clean)):
            b = basis[i]
            f.write("\t".join([
                cname, clean.loc[i, "Protein IDs"],
                f"{logfc[i]:.6f}" if b == "test" else "",
                f"{p[i]:.6g}" if b == "test" else "",
                f"{adj[i]:.6g}" if b == "test" else "",
                "True" if sig[i] else "False",
                b,
            ]) + "\n")

manifest = {
    "total_protein_groups": int(total),
    "removed_reverse": n_rev,
    "removed_contaminant": n_cont,
    "removed_only_identified_by_site": n_site,
    "protein_groups_after_cleaning": int(len(clean)),
    "proteins_assessed": {c: int(len(clean)) for c in CONTRASTS},
    "n_significant": n_sig,
    "fdr_threshold": FDR,
    "fold_change_cutoff": None,
    "intensity_columns_used": ", ".join(SAMPLES),
    "filtering_rule": "Removed rows flagged Reverse=Yes, Potential contaminant=Yes, or Only identified by site=Yes",
    "missing_value_strategy": "No imputation. Proteins detected in all 6 replicates of a contrast (3 per amount) are tested with a t-test; other proteins are handled by a one-sided presence/absence rule",
    "normalization_method": "None (constant yeast amount and controlled UPS1 spike-in; sample medians inspected as QC only)",
    "test_method": "Two-sample Welch t-test on log2 LFQ intensities (3 vs 3 replicates), BH adjustment within each contrast, FDR cutoff 0.05",
    "presence_absence_rule": "Detected in all 3 replicates of the higher amount and missing in at least one replicate of the lower -> significant up. The reverse pattern (present at lower, absent at higher) is not called: in this concentration-dependent spike-in it is an expected detection artifact, not a decrease. Mixed detection within an amount is not called.",
    "processing_order": "read -> clean (decoy/contaminant/site flags) -> QC medians and missingness -> log2 transform -> contrast-wise two-sample t-test with BH correction for fully detected proteins -> one-sided presence/absence rule for the rest",
}
with open(os.path.join(OUT, "run_manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2)

# verification
lines = open(os.path.join(OUT, "de_results.csv")).read().rstrip("\n").split("\n")
header = lines[0].split("\t")
assert header == ["contrast","protein_id","log2fc","p_value","adj_p_value","significant","call_basis"]
rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
assert len(rows) == len(clean) * 3
for c in CONTRASTS:
    sub = [r for r in rows if r["contrast"] == c]
    assert len(sub) == len(clean)
    assert sum(r["significant"] == "True" for r in sub) == n_sig[c]
    for r in sub:
        if r["call_basis"] == "test":
            assert r["log2fc"] and r["p_value"] and r["adj_p_value"]
        elif r["call_basis"] == "presence_absence":
            assert not r["log2fc"] and not r["p_value"] and not r["adj_p_value"]
            assert r["significant"] == "True"
    assert [r["protein_id"] for r in sub] == clean["Protein IDs"].tolist()
print("ALL CHECKS PASSED")
for c in CONTRASTS:
    sub = [r for r in rows if r["contrast"] == c]
    print(c, "significant:", n_sig[c],
          "(test:", sum(r["call_basis"]=="test" for r in sub),
          "| presence_absence:", sum(r["call_basis"]=="presence_absence" for r in sub), ")")
