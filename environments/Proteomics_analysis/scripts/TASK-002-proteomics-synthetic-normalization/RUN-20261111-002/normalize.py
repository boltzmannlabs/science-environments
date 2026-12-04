"""Reproducible LFQ log2 normalization; reads only the supplied intensity CSV."""

# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-002-proteomics-synthetic-normalization/raw_protein_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002")))

import csv
import json
import math
from pathlib import Path
from statistics import median

ROOT = _PROTEOMICS_ROOT
INPUT = _PROTEOMICS_INPUT
OUT = _PROTEOMICS_OUTPUT

with INPUT.open(newline="") as handle:
    reader = csv.DictReader(handle)
    if reader.fieldnames is None or reader.fieldnames[0] != "Protein_ID":
        raise ValueError("Expected Protein_ID as first column")
    columns = reader.fieldnames[1:]
    if columns != [f"Control_Rep{i}" for i in range(1, 4)] + [f"Treated_Rep{i}" for i in range(1, 4)]:
        raise ValueError("Unexpected sample columns")
    records = list(reader)
ids = [record["Protein_ID"] for record in records]
if len(ids) != len(set(ids)) or not all(ids):
    raise ValueError("Empty or duplicate protein IDs")
raw = []
for record in records:
    row = []
    for col in columns:
        text = record[col].strip()
        if text:
            value = float(text)
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"Nonpositive or nonfinite observed intensity at {record['Protein_ID']}, {col}")
            row.append(math.log2(value))
        else:
            row.append(None)
    raw.append(row)
missing = sum(value is None for row in raw for value in row)
if any(sum(value is not None for value in row[g:g+3]) < 2 for row in raw for g in (0, 3)):
    raise ValueError("At least two replicates per condition are required for imputation")

# Robust median-of-ratios in log space. Row medians remove protein abundance;
# sample medians of these contrasts estimate global multiplicative run effects.
row_centers = [median(v for v in row if v is not None) for row in raw]
raw_offsets = [median(row[j] - row_centers[i] for i, row in enumerate(raw) if row[j] is not None)
               for j in range(len(columns))]
center = median(raw_offsets)
offsets = [value - center for value in raw_offsets]
normalized = [[None if v is None else v - offsets[j] for j, v in enumerate(row)] for row in raw]

# Missing values are estimated from the other two replicates of the SAME condition
# after normalization; never borrow treated values to fill control values (or vice versa).
for row in normalized:
    for j, value in enumerate(row):
        if value is None:
            group_start = 0 if j < 3 else 3
            peers = [row[k] for k in range(group_start, group_start + 3) if k != j and row[k] is not None]
            row[j] = median(peers)

assert all(math.isfinite(v) for row in normalized for v in row)
OUT.mkdir(parents=True, exist_ok=True)
with (OUT / "normalized_matrix_log2.csv").open("w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(["protein_id", *columns])
    writer.writerows([[protein_id, *[format(v, ".12g") for v in row]]
                      for protein_id, row in zip(ids, normalized)])
with (OUT / "run_manifest.json").open("w") as handle:
    json.dump({
        "total_input_proteins": len(set(ids)),
        "output_proteins": len(normalized),
        "imputed_value_cells": missing,
        "normalization_method": "log2 median-of-ratios (subtract each sample's median protein-centered log2 intensity; offsets centered at their median)",
        "imputation_method": "mean of the other two same-condition replicates on normalized log2 scale (median of two)",
        "processing_order": "log2 -> estimate sample offsets from observed values -> normalize observed values -> impute missing values",
    }, handle, indent=2)
    handle.write("\n")

before = [median(row[j] for row in raw if row[j] is not None) for j in range(6)]
after = [median(row[j] for row in normalized) for j in range(6)]
condition_diffs = [median(row[3:6]) - median(row[0:3]) for row in normalized]
report = [
    "Input: simulated LFQ protein intensities, raw linear scale.",
    f"Protein rows: {len(records)}; missing intensity cells: {missing}; nonpositive observed intensities: 0.",
    "Sample distribution (observed log2 median before; estimated sample offset; log2 median after):",
]
report.extend(f"  {col}: {b:.4f}; {o:+.4f}; {a:.4f}"
              for col, b, o, a in zip(columns, before, offsets, after))
report += [
    "The large sample-wide median shifts relative to within-condition agreement indicate run-level effects.",
    "Median-of-ratios uses protein-centered data to reduce dependence on which proteins happen to be missing and assumes most proteins do not have a directional condition-wide response.",
    "Offsets are estimated before imputation to avoid letting filled cells influence normalization.",
    "A single offset is subtracted per sample, preserving observed within-sample ranking and all protein-specific condition contrasts apart from global run shifts.",
    f"Median per-protein Treated-minus-Control contrast after processing: {median(condition_diffs):+.4f} log2; individual contrasts are NOT forced to zero.",
    "Missing cells are filled using the two observed same-condition replicates after run correction; this assumes replicate variation is predominantly technical.",
    "Uncertainty: without external controls, a truly global biological change is not identifiable separately from a technical sample shift.",
    "No proteins were filtered; no differential-expression tests or classifiers were run.",
]
(OUT / "analysis_report.txt").write_text("\n".join(report) + "\n")
print(f"Wrote {len(normalized)} protein rows; {missing} imputed values; offsets {[round(o, 4) for o in offsets]}")
