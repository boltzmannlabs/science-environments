#!/usr/bin/env python3
"""Two-group log2 LFQ analysis with abundance-trend empirical-Bayes variance moderation.

Run from the repository root: python3 scripts/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/analyze_proteomics.py
Uses only the supplied CSV; no filtering, transformation, or renormalization.
"""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-003-proteomics-synthetic-differential-expression/protein_log2_normalized.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003")))

import json
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.special import digamma, polygamma
from scipy.stats import t as student_t

ROOT = _PROTEOMICS_ROOT
INFILE = _PROTEOMICS_INPUT
OUTDIR = _PROTEOMICS_OUTPUT
COLUMNS = ["Protein_ID", *(f"Control_Rep{i}" for i in (1, 2, 3)),
           *(f"Treated_Rep{i}" for i in (1, 2, 3))]
FDR = 0.05
N_BINS = 12


def bh(p):
    """Benjamini-Hochberg adjusted p values across *all* input proteins."""
    order = np.argsort(p)
    adjusted = np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    result = np.empty(len(p))
    result[order] = np.clip(adjusted, 0, 1)
    return result


def main():
    data = pd.read_csv(INFILE, dtype={"Protein_ID": str})
    if list(data.columns) != COLUMNS or len(data) != 500:
        raise ValueError("Unexpected schema or protein count")
    if data.Protein_ID.isna().any() or not data.Protein_ID.is_unique:
        raise ValueError("Missing or duplicated protein identifier")
    values = data[COLUMNS[1:]].to_numpy(dtype=float)
    if not np.isfinite(values).all():
        raise ValueError("Abundances must be finite with no missing entries")

    control, treated = values[:, :3], values[:, 3:]
    fc = treated.mean(axis=1) - control.mean(axis=1)
    abundance = values.mean(axis=1)
    # Two independent three-replicate groups, equal-sized design: residual df = 4.
    df_resid = 4
    pooled_variance = (control.var(axis=1, ddof=1) + treated.var(axis=1, ddof=1)) / 2
    if np.any(pooled_variance <= 0):
        raise ValueError("Non-positive residual variance")

    # Smooth intensity trend in expected log residual variance (no proteins omitted).
    # Quantile bins have near-equal counts; PCHIP prevents splines overshooting at
    # the edges. The smooth prior depends on overall abundance, never on fold change.
    sorted_idx = np.argsort(abundance)
    groups = np.array_split(sorted_idx, N_BINS)
    centers = np.array([np.mean(abundance[g]) for g in groups])
    log_var_bin_means = np.array([np.mean(np.log(pooled_variance[g])) for g in groups])
    expected_log_var = PchipInterpolator(centers, log_var_bin_means,
                                         extrapolate=False)(np.clip(abundance, centers[0], centers[-1]))
    # Var(log(s^2) | prior scale) = trigamma(df_resid/2) + trigamma(df_prior/2).
    # Estimate remaining cross-protein variability and invert the trigamma.
    residual_log_var = np.log(pooled_variance) - expected_log_var
    excess = float(np.var(residual_log_var, ddof=N_BINS) - polygamma(1, df_resid / 2))
    if excess <= 0:
        raise ValueError("Variance prior degrees of freedom not identifiable")
    df_prior = float(2 * brentq(lambda shape: polygamma(1, shape) - excess,
                                 0.01, 1e6))
    # E(log s^2) = log(prior scale) + psi(df_resid/2)-log(df_resid/2)
    #                        + log(df_prior/2)-psi(df_prior/2).
    log_prior_scale = expected_log_var - (digamma(df_resid / 2) - np.log(df_resid / 2)) \
                      - (np.log(df_prior / 2) - digamma(df_prior / 2))
    prior_variance = np.exp(log_prior_scale)
    posterior_variance = (df_prior * prior_variance + df_resid * pooled_variance) / (df_prior + df_resid)
    standard_error = np.sqrt(posterior_variance * (1/3 + 1/3))
    tstat = fc / standard_error
    p = 2 * student_t.sf(np.abs(tstat), df=df_prior + df_resid)
    q = bh(p)
    significant = q <= FDR

    result = pd.DataFrame({"protein_id": data.Protein_ID, "log2fc": fc,
                           "p_value": p, "adj_p_value": q,
                           "significant": significant})
    manifest = {"total_proteins": int(len(result)),
                "n_significant": int(significant.sum()),
                "n_up": int((significant & (fc > 0)).sum()),
                "n_down": int((significant & (fc < 0)).sum()),
                "fdr_threshold": FDR,
                "test_method": ("Two-sided independent-groups moderated pooled-variance t test; "
                                "3 versus 3 replicates; residual df=4; empirical-Bayes "
                                "scaled-inverse-chi-square variance prior with 12-bin "
                                "PCHIP abundance trend; prior df fitted from "
                                "log-variance moments; posterior df=4+prior df"),
                "multiple_testing_correction": "Benjamini-Hochberg FDR across all 500 proteins",
                "fold_change_cutoff": None}
    OUTDIR.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTDIR / "de_results.csv", index=False, float_format="%.16g")
    (OUTDIR / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    report = (
        "Input: 500 unique protein IDs, six log2-normalized LFQ abundances per protein, "
        "three Control and three Treated; no missing/nonfinite values.\n"
        "Estimand: treated mean minus control mean (log2 units). "
        "Groups assumed independent and unpaired; pairing/batch information unavailable.\n"
        f"Observed pooled within-protein SD quantiles (5%, 25%, 50%, 75%, 95%): "
        f"{np.quantile(np.sqrt(pooled_variance), [.05,.25,.5,.75,.95]).round(4).tolist()}.\n"
        f"Prior variance df estimated from cross-protein log variance moments: {df_prior:.4f}; "
        f"prior variance range: {prior_variance.min():.4g} to {prior_variance.max():.4g}.\n"
        "Independent-group moderated two-sided t tests share strength among proteins: "
        "n=3/group leaves noisy protein-wise variance estimates, and variance depends "
        "on average abundance. Trend-based shrinkage preserves each protein and its "
        "observed mean contrast. Twelve equal-count abundance bins estimate the "
        "expected log variance and PCHIP interpolates between bins. "
        "A scaled-inverse-chi-square prior yields posterior variances and "
        "t(df=4+prior df) p-values.\n"
        f"Benjamini-Hochberg across 500 tests, adjusted p <= {FDR}, no fold-change cutoff: "
        f"{manifest['n_significant']} discoveries ({manifest['n_up']} up, "
        f"{manifest['n_down']} down).\n"
        "Caveats: the empirical-Bayes prior and t model are approximations; the "
        "small replicate count cannot robustly check per-protein normality, identify "
        "outliers, or validate independence. FDR is expected rather than guaranteed "
        "for a particular list and assumes calibrated p-values with suitable "
        "cross-protein dependence. Significant does not imply biological mechanism.\n"
        f"Software: Python /usr/bin/python3, numpy {np.__version__}, "
        f"pandas {pd.__version__}, scipy {scipy.__version__}.\n"
    )
    (OUTDIR / "analysis_report.txt").write_text(report)
    print(json.dumps({"manifest": manifest, "df_prior": df_prior,
                      "variance_excess": excess, "p_quantiles": np.quantile(p,[0,.01,.05,.25,.5,.75,1]).tolist()},
                     indent=2))


if __name__ == "__main__":
    main()
