# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-001-proteomics-synthetic-imputation/raw_protein_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001")))

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.impute import KNNImputer

INPUT = Path(str(_PROTEOMICS_INPUT))
OUTPUT = Path(str(_PROTEOMICS_OUTPUT))
SAMPLE_COLS = ['Control_Rep1','Control_Rep2','Control_Rep3','Treated_Rep1','Treated_Rep2','Treated_Rep3']
MIN_VALID = 3

def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(INPUT)
    raw = raw.set_index('Protein_ID')
    X = raw.loc[:, SAMPLE_COLS].astype(float)

    valid_counts = X.notna().sum(axis=1)
    status = np.where(valid_counts >= MIN_VALID, 'retained', 'excluded')
    reason = np.where(status == 'retained', '', np.where(valid_counts == 0, 'no_valid_values', 'excessive_missing_values'))
    qc = pd.DataFrame({'protein_id': X.index, 'status': status, 'exclusion_reason': reason})

    kept_ids = X.index[status == 'retained']
    Y = np.log2(X.loc[kept_ids].to_numpy(dtype=float))
    mask = np.isnan(Y)

    # Fit imputation on observed log2 intensities. K=3 uses the closest observed
    # proteins in the six-run feature space and preserves protein-specific abundance.
    imputer = KNNImputer(n_neighbors=3, weights='distance')
    imputed = imputer.fit_transform(Y)
    imputed_count = int(mask.sum())

    out = pd.DataFrame(imputed, columns=SAMPLE_COLS)
    out.insert(0, 'protein_id', kept_ids)
    out.to_csv(OUTPUT / 'imputed_matrix_log2.csv', index=False)
    qc.to_csv(OUTPUT / 'protein_qc.csv', index=False)

    manifest = {
        'total_input_proteins': int(len(X)),
        'retained_proteins': int(len(kept_ids)),
        'excluded_proteins': int((status == 'excluded').sum()),
        'imputed_value_cells': imputed_count,
        'filter_rule': 'Retain proteins with at least 3 observed intensities out of 6; exclude the rest.',
        'imputation_method': 'Distance-weighted K-nearest-neighbors imputation (K=3) on log2-transformed intensities, fitted using observed values only.',
    }
    (OUTPUT / 'run_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')

    pre = np.concatenate(raw.loc[:, SAMPLE_COLS].to_numpy(dtype=float).reshape(-1, 6), axis=0)
    pre = pre[np.isfinite(pre)]
    post = pd.read_csv(OUTPUT / 'imputed_matrix_log2.csv').set_index('protein_id').loc[:, SAMPLE_COLS].to_numpy().reshape(-1)
    report = f"""Proteomics QC and imputation report
====================================
Input proteins: {len(X)}
Retained: {len(kept_ids)}
Excluded: {(status == 'excluded').sum()}
Missing cells among retained proteins: {imputed_count}

Raw observed intensities:
- min: {np.min(pre):.3f}
- median: {np.median(pre):.3f}
- max: {np.max(pre):.3f}
- skew: {stats.skew(pre):.3f}

Log2 imputed matrix:
- min: {np.min(post):.3f}
- median: {np.median(post):.3f}
- max: {np.max(post):.3f}
- skew: {stats.skew(post):.3f}

Missingness is nonrandom: proteins with few detections are excluded, while retained
proteins contain scattered missing runs. Transforming first places LFQ intensities on
a scale with smaller dynamic range and more symmetric protein-wise distributions.
KNN in protein-by-sample space uses abundance similarity to estimate absent runs while
leaving every observed value unchanged.
"""
    (OUTPUT / 'analysis_report.txt').write_text(report)

    # Validate before reporting success.
    out_check = pd.read_csv(OUTPUT / 'imputed_matrix_log2.csv').set_index('protein_id')
    qc_check = pd.read_csv(OUTPUT / 'protein_qc.csv')
    assert out_check.columns.tolist() == SAMPLE_COLS
    assert len(qc_check) == len(raw)
    assert set(out_check.index) == set(qc_check.loc[qc_check.status == 'retained', 'protein_id'])
    assert not np.isnan(out_check.to_numpy()).any()
    observed = X.loc[kept_ids, SAMPLE_COLS]
    np.testing.assert_allclose(np.where(observed.notna().to_numpy(), out_check.to_numpy(), np.nan), np.log2(observed).to_numpy(), rtol=1e-12, atol=0, equal_nan=True)
    print(json.dumps(manifest))
    print(OUTPUT)

if __name__ == '__main__':
    main()
