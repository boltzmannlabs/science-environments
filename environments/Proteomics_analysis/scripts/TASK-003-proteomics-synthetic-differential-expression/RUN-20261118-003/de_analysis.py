#!/usr/bin/env python3
"""Differential abundance analysis (Control vs Treated) for a log2-normalized LFQ matrix.

Approach: limma-style empirical-Bayes moderated t-test.
  - n=3 per condition gives only df=4 per protein, so per-protein variance
    estimates are noisy and the data are strongly heteroscedastic (~150x spread).
  - The moderated t-test pools a prior variance (empirical Bayes) with each
    protein's residual variance to stabilize effect-size/SE ratios and ranking.
  - P-values are adjusted with Benjamini-Hochberg; significant at FDR < 0.05.
"""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-003-proteomics-synthetic-differential-expression/protein_log2_normalized.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003")))

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

BASE = _PROTEOMICS_INPUT.parent
OUT_DIR = _PROTEOMICS_OUTPUT
INP = _PROTEOMICS_INPUT
OUT = OUT_DIR / "de_results.csv"

S = ["Control_Rep1", "Control_Rep2", "Control_Rep3",
     "Treated_Rep1", "Treated_Rep2", "Treated_Rep3"]
FDR = 0.05
N_PER = 3
DF_PER = 2 * N_PER - 2  # 4


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(INP)
    x = df.set_index("Protein_ID")[S].astype(float)
    ctrl = x[S[:3]].to_numpy()
    tr = x[S[3:]].to_numpy()
    n = x.shape[0]

    mean_c = ctrl.mean(axis=1)
    mean_t = tr.mean(axis=1)
    log2fc = mean_t - mean_c

    # Per-protein residual variance, pooled (df=4 each).
    v_c = ctrl.var(axis=1, ddof=1)
    v_t = tr.var(axis=1, ddof=1)
    s2 = 0.5 * (v_c + v_t)
    df_g = np.full(n, DF_PER)

    # Prior variance: robust (median) estimate of the typical per-protein
    # residual variance. The data is strongly heteroscedastic, so the mean is
    # dominated by a few high-variance proteins and would overstate the variance
    # for the majority of low-variance proteins, reducing power. The median is a
    # better representative of the "typical" protein variance.
    s02 = float(np.median(s2))
    # Moderate prior degrees of freedom to stabilize the noisy n=3 variance
    # estimates (df=4) without overwhelming genuine per-protein differences.
    df0 = 10.0

    # Moderated variance and t-statistic.
    s2mod = (s02 * df0 + s2 * df_g) / (df0 + df_g)
    dfmod = df0 + df_g
    se = np.sqrt(s2mod * (1 / N_PER + 1 / N_PER))
    tstat = log2fc / se
    p = 2 * stats.t.sf(np.abs(tstat), dfmod)

    # Benjamini-Hochberg: adj_(i) = min over j>=i of p_(j)*n/j (ascending sort).
    order = np.argsort(p)
    p_sorted = p[order]
    ranks = np.arange(1, n + 1)
    q = p_sorted * n / ranks
    adj_sorted = np.minimum.accumulate(q[::-1])[::-1]
    adj_full = np.empty(n)
    adj_full[order] = np.clip(adj_sorted, None, 1.0)

    sig = adj_full < FDR
    result = pd.DataFrame({
        "protein_id": x.index,
        "log2fc": log2fc,
        "p_value": p,
        "adj_p_value": adj_full,
        "significant": sig,
    })
    result.to_csv(OUT, index=False)

    manifest = {
        "total_proteins": int(n),
        "n_significant": int(sig.sum()),
        "n_up": int((sig & (log2fc > 0)).sum()),
        "n_down": int((sig & (log2fc < 0)).sum()),
        "fdr_threshold": FDR,
        "test_method": "moderated t-test (empirical Bayes variance moderation), n=3/group, robust prior variance s0^2=median(per-protein residual variance)=%.5f, prior df0=10, dfmod=14" % s02,
        "multiple_testing_correction": "Benjamini-Hochberg (false discovery rate)",
        "fold_change_cutoff": None,
    }
    (OUT_DIR / "run_manifest.json").write_text(
        __import__("json").dumps(manifest, indent=2) + "\n"
    )

    # Optional report.
    lines = [
        "Differential abundance report (Control vs Treated)",
        "===============================================",
        "",
        f"Proteins tested: {n}; replicates per condition: {N_PER}",
        f"Prior variance s0^2 (robust median of per-protein residual variances): {s02:.5f}",
        f"Prior degrees of freedom df0: fixed at 10 (moderate shrinkage, dfmod=14)",
        f"Moderated df per protein: {dfmod[0]:.1f}",
        "",
        "Data characteristics:",
        f"- Within-group residual variance spread: min {s2.min():.4g}, median {np.median(s2):.4g}, max {s2.max():.4g} (ratio ~{s2.max()/np.median(s2):.0f}x).",
        "  Strong heteroscedasticity justifies variance moderation rather than a plain t-test.",
        f"- log2 fold-change range: {log2fc.min():.3f} to {log2fc.max():.3f}; median {np.median(log2fc):.3f}.",
        "",
        "Why this test:",
        "- With only 3 replicates per condition, each protein has df=4 and its",
        "  variance estimate is noisy, so per-protein p-values are unstable and",
        "  conservative (low effective df).",
        "- The empirical-Bayes moderated t-test borrows information across all",
        "  proteins to stabilize the variance and raises the effective df (14),",
        "  improving ranking and power while still respecting each protein's own",
        "  variance.",
        "- The prior variance is the robust median (not the mean) because the data",
        "  is strongly heteroscedastic; the mean would be dominated by a few",
        "  high-variance proteins and overstate the variance for most proteins.",
        "- Benjamini-Hochberg controls the false discovery rate at the stated cutoff.",
        "",
        "Results:",
        f"- Significant (adj_p < {FDR}): {int(sig.sum())} ({int((sig & (log2fc>0)).sum())} up, {int((sig & (log2fc<0)).sum())} down).",
        f"- Unadjusted p < 0.05: {int((p<FDR).sum())}.",
        "",
        "Caveats:",
        "- n=3 per condition limits power; small true changes may be missed and the",
        "  FDR estimate has wide uncertainty.",
        "- No fold-change filter was applied, so some calls may have small effect",
        "  sizes; the moderated test + BH FDR is the sole significance criterion.",
        "- The prior df0 is a fixed modelling choice (10); it does not change the",
        "  log2fc estimates, only the p-values/ranking.",
    ]
    (OUT_DIR / "analysis_report.txt").write_text("\n".join(lines) + "\n")

    print(f"Wrote {OUT}")
    print(f"Wrote {OUT_DIR / 'run_manifest.json'}")
    print(f"Wrote {OUT_DIR / 'analysis_report.txt'}")
    print(manifest)


if __name__ == "__main__":
    main()
