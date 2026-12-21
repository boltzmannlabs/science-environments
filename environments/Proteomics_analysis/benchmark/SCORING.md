# Benchmark scoring guide

This guide explains the existing proteomics evaluators, their reference methods, and how to evaluate either saved run. The evaluator and helper source files define the exact calculations, edge cases, and rounding behaviour.

## Files and run layout

| Location or file | Purpose |
| --- | --- |
| `tasks/<task-folder>/task.md` | Analysis question, input description, required outputs, and constraints. |
| `tasks/<task-folder>/<input>` | Measurements supplied to the agent and evaluator. |
| `results/<task-folder>/<run-id>/artifacts/` | Agent-produced matrices or differential results, `run_manifest.json`, and optional `analysis_report.txt`. |
| `benchmark/evaluation/<task-folder>/evaluation.py` | Validation, scientific metrics, reference comparisons, and weighted score calculation. |
| `ground_truth_log2.csv` | True abundance matrices for Tasks 01, 02, and 04. |
| `ground_truth.csv` | Changed-protein labels and true fold changes for Task 03. |
| `meta.json` | Synthetic benchmark metadata, present for Tasks 01–04 and loaded where required by the evaluator. |
| `quant_methods.py` | Task 04 reference protein-quantification methods. |
| `reference_pipelines.py` | Task-specific reference analysis helpers for Tasks 05–07. |
| `faults.json` | Task 06 sample-fault metadata. |
| `results/<task-folder>/<run-id>/evaluation/benchmark_results_run_*.json` | Saved historical evaluation outputs, linked to their task and execution. |

Truth and reference assets are evaluation-only resources. Agents performing an analysis must follow their task's constraints on access to hidden evaluation material. Saved benchmark reports and the other run's outputs are not inputs to the reference pipelines.

## Scoring mechanism

1. Read the task input, submitted run outputs, and required truth assets.
2. Apply mandatory checks for required files, schemas, identifiers, and task-specific validity conditions. A failed gate returns an overall score of **0** before scientific components are calculated.
3. Measure the submitted output against ground truth. Run reference methods where needed and measure them against the same truth.
4. Convert measurements into component scores and combine them using task-specific weights.

Scores range from 0 to 1. Many components are clipped at 1: **a score of 1.0 can mean meeting or exceeding a reference standard, not necessarily perfect accuracy or complete detection**. QC, sample handling, and bookkeeping also contribute. Optional written analysis reports are recorded but not scored.

### Ground truth and references

Ground truth defines correctness: synthetic true values and changed-protein labels, or known species composition and concentration ratios. Reference methods define attainable performance standards on those data. The agent need not reproduce their exact output, and neither saved agent run serves as the reference for the other.

Several error-based components normally use:

```text
score = clip((baseline_error - agent_error) / (baseline_error - reference_error), 0, 1)
```

Matching the baseline earns 0; matching or beating the reference earns 1. Baselines and references differ by component. The source handles cases where their errors are indistinguishable.

Several detection components use:

```text
detection_score = clip(agent_recall / reference_recall, 0, 1) * fdr_score
```

Additional integrity checks apply in Tasks 05–07. Strong recall alone cannot earn full detection credit when false discoveries are excessive.

### Interpreting false discoveries

A true positive is a correctly called changed protein; a false positive is an unchanged protein called significant. Precision is `TP / (TP + FP)`. Recall is the fraction of eligible changed proteins found. Observed false-discovery proportion (FDP) is `FP / (TP + FP)`; false discovery rate (FDR) is its expectation across repeated experiments.

Tasks 03, 05, and 06 allow sampling variability around the declared FDR threshold, using a tolerance based on that threshold and the number of scored calls. Task 07 also allows the selected reference's FDP plus 0.05 when that is larger. Exceeding the tolerance progressively reduces FDR credit; this is not a universal pass/fail check at exactly 5% observed FDP.

Report raw metrics alongside scores. RMSE and observed FDP are better when lower; precision, recall, and ranking performance are better when higher. A full bookkeeping score confirms the implemented consistency checks, not every aspect of statistical correctness.

## Task weights

| Task | Contributions to the overall score |
| --- | --- |
| 01 — Imputation | Integrity 15%; bookkeeping 15%; QC 25%; imputation 45%. |
| 02 — Normalization | Alignment 30%; biological preservation 25%; accuracy 15%; integrity 10%; imputation 10%; bookkeeping 10%. |
| 03 — Differential expression | Detection 30%; FDR control 25%; ranking 15%; effect sizes 10%; bookkeeping 20%. |
| 04 — Protein quantification | Protein-profile accuracy 40%; fold-change accuracy 35%; bookkeeping 25%. |
| 05 — Mixed proteome | Cleaning 10%; detection 25%; FDR control 20%; ranking 15%; fold changes 15%; bookkeeping 15%. |
| 06 — Sample QC and differential analysis | Sample-fault handling 35%; detection 20%; FDR control 15%; ranking 10%; fold changes 10%; bookkeeping 10%. |
| 07 — Low-abundance spike-in | Combined contrast performance 85%; cleaning 5%; bookkeeping 10%. |

### Task 01: QC, log2 transformation, and imputation

- [Benchmark definition and detailed protocol](definitions/TASK-001-proteomics-synthetic-imputation/README.md)
- [Evaluator](evaluation/TASK-001-proteomics-synthetic-imputation/evaluation.py)

### Task 02: normalization

- [Benchmark definition and detailed protocol](definitions/TASK-002-proteomics-synthetic-normalization/README.md)
- [Evaluator](evaluation/TASK-002-proteomics-synthetic-normalization/evaluation.py)

### Task 03: differential expression

- [Benchmark definition and detailed protocol](definitions/TASK-003-proteomics-synthetic-differential-expression/README.md)
- [Evaluator](evaluation/TASK-003-proteomics-synthetic-differential-expression/evaluation.py)

### Task 04: peptide-to-protein quantification

- [Benchmark definition and detailed protocol](definitions/TASK-004-proteomics-synthetic-protein-quantification/README.md)
- [Evaluator](evaluation/TASK-004-proteomics-synthetic-protein-quantification/evaluation.py)

### Task 05: mixed human/E. coli proteome

- [Benchmark definition and detailed protocol](definitions/TASK-005-proteomics-end-to-end-mixed-proteome/README.md)
- [Evaluator](evaluation/TASK-005-proteomics-end-to-end-mixed-proteome/evaluation.py)

### Task 06: sample faults and differential analysis

- [Benchmark definition and detailed protocol](definitions/TASK-006-proteomics-end-to-end-real-world-qc/README.md)
- [Evaluator](evaluation/TASK-006-proteomics-end-to-end-real-world-qc/evaluation.py)

### Task 07: UPS1 low-abundance spike-in

- [Benchmark definition and detailed protocol](definitions/TASK-007-proteomics-end-to-end-spike-in-low-abundance/README.md)
- [Evaluator](evaluation/TASK-007-proteomics-end-to-end-spike-in-low-abundance/evaluation.py)

## Running an evaluation

Run from the repository root after installing the dependencies in [ENVIRONMENT_SPEC.md](../ENVIRONMENT_SPEC.md). Use a separate Python process per evaluator: Tasks 05–07 have different helpers sharing the import name `reference_pipelines`.

| Task ID | Task input path | `--truth` required? |
| --- | --- | --- |
| TASK-001-proteomics-synthetic-imputation | `tasks/TASK-001-proteomics-synthetic-imputation/raw_protein_intensities.csv` | Yes: `benchmark/reference_data/TASK-001-proteomics-synthetic-imputation` |
| TASK-002-proteomics-synthetic-normalization | `tasks/TASK-002-proteomics-synthetic-normalization/raw_protein_intensities.csv` | Yes: `benchmark/reference_data/TASK-002-proteomics-synthetic-normalization` |
| TASK-003-proteomics-synthetic-differential-expression | `tasks/TASK-003-proteomics-synthetic-differential-expression/protein_log2_normalized.csv` | Yes: `benchmark/reference_data/TASK-003-proteomics-synthetic-differential-expression` |
| TASK-004-proteomics-synthetic-protein-quantification | `tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv` | Yes: `benchmark/reference_data/TASK-004-proteomics-synthetic-protein-quantification` |
| TASK-005-proteomics-end-to-end-mixed-proteome | `tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt` | No: derived from input annotations and experiment design |
| TASK-006-proteomics-end-to-end-real-world-qc | `tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt` | Yes: `benchmark/reference_data/TASK-006-proteomics-end-to-end-real-world-qc` |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | `tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt` | No: derived from input annotations and experiment design |

For example, evaluate either saved run of TASK-001-proteomics-synthetic-imputation by setting `RUN` to `RUN-20261111-001` (legacy Run 1) or `RUN-20261118-001` (legacy Run 2). See the [run identifier mapping](../README.md#run-identifiers) for all tasks:

```bash
TASK_DIRECTORY=TASK-001-proteomics-synthetic-imputation
RUN=RUN-20261111-001
python3 -B "benchmark/evaluation/$TASK_DIRECTORY/evaluation.py" \
  --input "tasks/$TASK_DIRECTORY/raw_protein_intensities.csv" \
  --results "results/$TASK_DIRECTORY/$RUN/artifacts" \
  --truth "benchmark/reference_data/$TASK_DIRECTORY"
```

Task 07 does not need a separate truth directory:

```bash
TASK_DIRECTORY=TASK-007-proteomics-end-to-end-spike-in-low-abundance
RUN=RUN-20261118-007
python3 -B "benchmark/evaluation/$TASK_DIRECTORY/evaluation.py" \
  --input "tasks/$TASK_DIRECTORY/proteinGroups.txt" \
  --results "results/$TASK_DIRECTORY/$RUN/artifacts"
```

The evaluator code and its historical docstrings were preserved byte-for-byte during restructuring; use the current paths shown here rather than old paths in source comments.

These commands print JSON without saving reports. `-B` disables Python bytecode writes. To save a fresh report, append `--out /path/to/new_report.json`, choosing a new destination: `--out` overwrites an existing file at that path. Evaluators read completed outputs; they do not execute agent analysis scripts.

## Reading saved reports

Open `results/<task-folder>/<run-id>/evaluation/benchmark_results_run_1.json` or `benchmark_results_run_2.json` for the corresponding legacy run. The historical filenames and bytes are retained; use the [run identifier table](../README.md#run-identifiers) and run-level provenance to identify the matching execution. Inspect:

- `gate.passed` and `gate.errors` before interpreting `score`.
- `sections` for component scores, raw errors, counts, and consistency checks.
- `contrasts` for Task 07's per-comparison results.
- `weights` for aggregation rules, and task-specific reference fields for calibration diagnostics.

Do not interpret a score as the percentage of proteins correctly analysed. Compare runs of the same task using the same evaluator and report relevant raw metrics alongside aggregate scores. F1 can be calculated from discovery counts as an additional descriptive metric, but does not replace the existing score or directly enforce the declared FDR threshold.
