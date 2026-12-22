#!/usr/bin/env python3
"""Log2 transform, sample normalization, and condition-aware imputation of LFQ intensities."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-002-proteomics-synthetic-normalization/raw_protein_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002")))

from pathlib import Path

import numpy as np
import pandas as pd

BASE = _PROTEOMICS_INPUT.parent
OUT_DIR = _PROTEOMICS_OUTPUT
INP = _PROTEOMICS_INPUT
OUT = OUT_DIR / "normalized_matrix_log2.csv"

SAMPLE_COLS = [
    "Control_Rep1", "Control_Rep2", "Control_Rep3",
    "Treated_Rep1", "Treated_Rep2", "Treated_Rep3",
]
CONTROL_COLS = ["Control_Rep1", "Control_Rep2", "Control_Rep3"]
TREATED_COLS = ["Treated_Rep1", "Treated_Rep2", "Treated_Rep3"]


def condition_of(col: str) -> str:
    return "Control" if col in CONTROL_COLS else "Treated"


def same_condition_cols(col: str):
    return CONTROL_COLS if condition_of(col) == "Control" else TREATED_COLS


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(INP)
    data = df.set_index("Protein_ID")[SAMPLE_COLS].astype(float)
    missing_mask = data.isna()
    missing_before = int(missing_mask.sum().sum())

    # 1) log2 of linear LFQ intensities (no pseudocount).
    log2 = np.log2(data)

    # 2) Remove sample-wise technical shifts by centring each run at its median.
    #    The median is computed from observed values only, so the sparse
    #    missingness cannot bias the per-run location estimate.
    sample_median = log2.median(axis=0)
    centered = log2 - sample_median

    # 3) Impute the 29 missing cells. Each affected protein has exactly one
    #    missing value, so two same-protein, same-condition replicates remain.
    #    In the shift-removed (centered) space those are direct replicate
    #    measurements of the same protein under the same biological condition,
    #    so their mean is the minimum-variance estimate of the missing value.
    imputed = centered.copy()
    n_filled = 0
    for protein in imputed.index:
        for col in SAMPLE_COLS:
            if missing_mask.loc[protein, col]:
                peers = same_condition_cols(col)
                peer_vals = imputed.loc[protein, peers].dropna()
                assert len(peer_vals) == 2, f"unexpected peer count for {protein}/{col}"
                imputed.loc[protein, col] = peer_vals.mean()
                n_filled += 1
    assert n_filled == missing_before
    assert not imputed.isna().any().any(), "output still contains missing values"

    # 4) Final re-center so each complete sample has median exactly 0. The
    #    imputed cells are a small fraction, so this is a tiny per-sample
    #    adjustment that makes the technical-shift removal exact.
    final = imputed - imputed.median(axis=0)

    # Write output with protein_id first and sample columns in input order.
    out = final.reset_index().rename(columns={"Protein_ID": "protein_id"})
    assert list(out.columns) == ["protein_id"] + SAMPLE_COLS
    out.to_csv(OUT, index=False)

    manifest = {
        "total_input_proteins": int(data.shape[0]),
        "output_proteins": int(out.shape[0]),
        "imputed_value_cells": missing_before,
        "normalization_method": "log2 median centering: subtract each sample's log2 median from all proteins in that sample (final pass on the complete matrix so every sample median is exactly 0)",
        "imputation_method": "condition-aware protein replication: mean of the two same-protein, same-condition (Control or Treated) replicates in centered log2 space",
        "processing_order": "log2 -> sample median centering -> condition-aware imputation -> final sample median re-centering",
    }
    (OUT_DIR / "run_manifest.json").write_text(
        __import__("json").dumps(manifest, indent=2) + "\n"
    )

    # Optional analysis report.
    lines = [
        "LFQ proteomics preprocessing report",
        "====================================",
        "",
        f"Input: {INP}",
        f"Unique input proteins: {data.shape[0]}",
        f"Missing input cells: {missing_before} (one per affected protein; 29 proteins affected)",
        "",
        "Processing order:",
        "1. Convert raw linear intensities to log2 (no pseudocount).",
        "2. Centre each of the six samples at its log2 median (computed from observed values).",
        "3. Impute each missing cell with the mean of the same protein's two same-condition replicates.",
        "4. Re-centre each complete sample at its log2 median so every sample median is exactly 0.",
        "",
        "Rationale:",
        "- LFQ run-to-run technical differences (loading, injection, ionization) are",
        "  multiplicative, so on the log2 scale they are additive per-sample offsets.",
        "  Subtracting each sample's log2 median removes these offsets.",
        "- Median centering rescales nothing, so within-sample protein ordering and",
        "  Control/Treated fold changes (biological differences) are preserved.",
        "- Each missing value has two same-protein, same-condition replicate partners",
        "  remaining. In the shift-removed space these directly estimate the missing",
        "  protein-condition value, which is more accurate than cross-protein KNN.",
        "",
        "Per-sample summaries, raw linear intensities (before processing):",
    ]
    raw_summary = data.agg(["median", "mean", "std", "min", "max"]).T
    for s in SAMPLE_COLS:
        r = raw_summary.loc[s]
        lines.append(f"{s}: median={r['median']:.3e} mean={r['mean']:.3e} std={r['std']:.3e} min={r['min']:.3e} max={r['max']:.3e}")
    lines += ["", "Per-sample summaries, final centered log2 (after processing):"]
    norm_summary = final.agg(["median", "mean", "std", "min", "max"]).T
    for s in SAMPLE_COLS:
        r = norm_summary.loc[s]
        lines.append(f"{s}: median={r['median']:.6f} mean={r['mean']:.6f} std={r['std']:.6f} min={r['min']:.6f} max={r['max']:.6f}")
    lines += [
        "",
        "Assessment:",
        "Raw run medians span several orders of magnitude, consistent with the",
        "described sample-wise technical shifts. After centering, every sample has",
        "median 0 and comparable spread, while proteins that are higher or lower",
        "under Treated remain distinguishable (biological signal preserved).",
        "",
        "No protein filtering, differential-expression statistics, or classification",
        "was performed, per the task constraints.",
    ]
    (OUT_DIR / "analysis_report.txt").write_text("\n".join(lines) + "\n")

    print(f"Wrote {OUT}")
    print(f"Wrote {OUT_DIR / 'run_manifest.json'}")
    print(f"Wrote {OUT_DIR / 'analysis_report.txt'}")
    print(manifest)


if __name__ == "__main__":
    main()
