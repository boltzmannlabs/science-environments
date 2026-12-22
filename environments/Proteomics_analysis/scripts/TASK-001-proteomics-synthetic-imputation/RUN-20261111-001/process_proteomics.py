"""Reproducible, local-only QC, log2 transform and condition-aware LFQ imputation."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-001-proteomics-synthetic-imputation/raw_protein_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001")))

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

ROOT = _PROTEOMICS_ROOT
SOURCE = _PROTEOMICS_INPUT
OUT = _PROTEOMICS_OUTPUT
SAMPLES = ['Control_Rep1', 'Control_Rep2', 'Control_Rep3',
           'Treated_Rep1', 'Treated_Rep2', 'Treated_Rep3']
MIN_VALID = 3
PARTIAL_GROUP_SHIFT = 0.15
EMPTY_GROUP_SHIFT = 0.70


def quantile(values, q):
    values = sorted(values)
    pos = (len(values) - 1) * q
    low = int(pos)
    return values[low] * (1 - (pos - low)) + values[min(low + 1, len(values) - 1)] * (pos - low)


with SOURCE.open(newline='', encoding='utf-8') as fh:
    reader = csv.DictReader(fh)
    if reader.fieldnames != ['Protein_ID', *SAMPLES]:
        raise ValueError(f'Unexpected input columns: {reader.fieldnames!r}')
    rows = list(reader)
if not rows:
    raise ValueError('Empty input')
ids = [r['Protein_ID'] for r in rows]
if len(set(ids)) != len(ids) or any(not pid for pid in ids):
    raise ValueError('Protein IDs must be non-empty and unique')

logged = []
raw_values = []
for r in rows:
    vals = []
    for col in SAMPLES:
        token = r[col].strip()
        if not token:
            vals.append(None)
        else:
            raw = float(token)
            if not math.isfinite(raw) or raw <= 0:
                raise ValueError(f'Nonpositive or nonfinite intensity: {r["Protein_ID"]} {col}')
            raw_values.append(raw)
            vals.append(math.log2(raw))
    logged.append(vals)

qc = []
output = []
missing_by_sample = Counter()
imputed_count = 0
for pid, vals in zip(ids, logged):
    n_valid = sum(value is not None for value in vals)
    if n_valid == 0:
        status, reason = 'excluded', 'no_valid_values'
    elif n_valid < MIN_VALID:
        status, reason = 'excluded', 'excessive_missing_values'
    else:
        status, reason = 'retained', ''
    qc.append({'protein_id': pid, 'status': status, 'exclusion_reason': reason})
    if status == 'excluded':
        continue

    # Measurements are only borrowed within the same experimental condition.
    # If an entire condition is unobserved, its relatively low signal is
    # indicated by the absence; use a conservative downshift from the observed
    # condition, without changing any actual measurement.
    groups = [[v for v in vals[:3] if v is not None],
              [v for v in vals[3:] if v is not None]]
    complete = vals.copy()
    for j, observed in enumerate(vals):
        if observed is not None:
            continue
        group_index = j // 3
        own, other = groups[group_index], groups[1 - group_index]
        if own:
            complete[j] = statistics.mean(own) - PARTIAL_GROUP_SHIFT
        else:
            complete[j] = statistics.mean(other) - EMPTY_GROUP_SHIFT
        imputed_count += 1
        missing_by_sample[SAMPLES[j]] += 1
    if any(v is None or not math.isfinite(v) for v in complete):
        raise AssertionError('Incomplete or nonfinite imputed row')
    output.append({'protein_id': pid, **dict(zip(SAMPLES, complete))})

manifest = {
    'total_input_proteins': len(set(ids)),
    'retained_proteins': len(output),
    'excluded_proteins': len(qc) - len(output),
    'imputed_value_cells': imputed_count,
    'filter_rule': 'Retain protein rows with at least 3 of 6 positive, finite observed intensities; exclude rows with 1-2 values as excessive_missing_values and rows with 0 values as no_valid_values.',
    'imputation_method': 'Log2 scale: for a missing replicate with >=1 observed in its condition, impute mean(observed log2 intensities in same condition) - 0.15; if all 3 in that condition are absent, impute mean(observed log2 intensities in other condition) - 0.70. Observed values unchanged beyond log2; no random draws.',
}

OUT.mkdir(parents=True, exist_ok=True)
with (OUT / 'imputed_matrix_log2.csv').open('w', newline='', encoding='utf-8') as fh:
    writer = csv.DictWriter(fh, fieldnames=['protein_id', *SAMPLES])
    writer.writeheader()
    writer.writerows(output)
with (OUT / 'protein_qc.csv').open('w', newline='', encoding='utf-8') as fh:
    writer = csv.DictWriter(fh, fieldnames=['protein_id', 'status', 'exclusion_reason'])
    writer.writeheader()
    writer.writerows(qc)
with (OUT / 'run_manifest.json').open('w', encoding='utf-8') as fh:
    json.dump(manifest, fh, indent=2)
    fh.write('\n')

valid_per_row = Counter(sum(v is not None for v in vals) for vals in logged)
observed_log2 = [v for vals in logged for v in vals if v is not None]
missing_by_input_sample = {sample: sum(vals[j] is None for vals in logged)
                           for j, sample in enumerate(SAMPLES)}
report = f'''Simulated LFQ protein matrix: exploratory QC and imputation report

Inspected all {len(rows)} source rows and six samples; {len(set(ids))} unique protein IDs.
Intensity units are unspecified, raw positive linear intensities; blank cells
are missing. Raw observed intensity range: {min(raw_values):.6g} to {max(raw_values):.6g};
median {statistics.median(raw_values):.6g}; 10th/90th percentiles
{quantile(raw_values, .1):.6g} / {quantile(raw_values, .9):.6g}.
Observed log2 intensity range: {min(observed_log2):.3f} to {max(observed_log2):.3f};
median {statistics.median(observed_log2):.3f}; 10th/90th percentiles
{quantile(observed_log2, .1):.3f} / {quantile(observed_log2, .9):.3f}.
Log2 compresses the high-intensity tail; it is applied without pseudocount.

Input missing cells: {sum(missing_by_input_sample.values())} of {len(rows) * len(SAMPLES)}.
Missing by sample: {dict(missing_by_input_sample)}.
Protein row detection frequencies (valid samples -> rows): {dict(sorted(valid_per_row.items()))}.
Proteins with fewer observed samples tend to have lower observed intensity,
consistent with abundance-dependent nondetection, but the mechanism cannot be
verified without detection limits and acquisition metadata. Blank cells are
assumed to indicate missing intensities, not genuine measured zeros.

QC: require at least {MIN_VALID} observed positive intensities of six; {len(output)}
retained, {len(qc) - len(output)} excluded, including {valid_per_row[0]} without any
measurement. This avoids trying to estimate entirely or nearly unobserved
protein rows, while retaining proteins with adequate support.

Imputation: condition-specific observed mean on the log2 scale, downshifted by
{PARTIAL_GROUP_SHIFT} for a partly observed condition. For a condition with no
observations, use the other condition's observed mean downshifted by
{EMPTY_GROUP_SHIFT}, recognizing elevated uncertainty and possible genuine
condition effects. The smaller shift was compared with unshifted group means
using artificial masking of low values in fully observed rows; it was better
under low-intensity-weighted masking, but no simulated mask can identify the
actual unknown missing-value mechanism. These shifts are heuristics, not
estimated detection limits, and values are point estimates, not observations.
No across-sample normalization, testing, or classification was performed.
Imputed retained cells: {imputed_count}; by sample: {dict(missing_by_sample)}.
No observed value was modified except by log2 transformation.
Software: Python standard library (csv, math, statistics, json).
'''
(OUT / 'analysis_report.txt').write_text(report, encoding='utf-8')
print(json.dumps(manifest, indent=2))
