# PBMC3k evaluator

Evaluator-only. Keep this directory and benchmark references outside a task-solving
agent's workspace. The task specification is the public contract.

## Current layout

Definitions and rubrics: `../../benchmark/definitions/<task-directory>/`.
Reference tables: `../../benchmark/reference_data/<task-directory>/`.
Historical evaluations: `../../results/<task-directory>/<run>/evaluation/historical_metrics.json`.
The original files are preserved in [legacy_originals](legacy_originals/).

Task-specific directory paths use the complete folder name, such as
`TASK-001-pbmc3k-qc-filtering` or `TASK-004-3kpbmc-celltype-annotation`.
Metadata retains the stable short task ID (for example, `TASK-001`) and records
the previous value as `legacy_task_id`. The scorer also accepts legacy task IDs
when it can match them to a preserved benchmark definition.

## Important limitation

The inherited grader modules had mismatched file assignments and a circular
import. Five modules have been reassigned using the exact existing source, with
no changes to their scientific formulas. Rubrics containing `report` stop with an
explicit error because report-dependent scoring is not supported by the current
evaluator. Saved scores remain historical evidence; scorer execution does not
reproduce those saved evaluations.

## Invocation

From the Omics environment directory:

```bash
python benchmark/evaluation/pbmc3k_benchmark/score.py --help
```

`--bench-dir` selects the benchmark root containing `definitions/` and
`reference_data/`. Its default is this environment's benchmark directory, unless
`PBMC_REF_DIR` is set. Original flat roots containing `<task>/task_spec.json` plus
reference files are also supported.

The output directory must contain logical task-contract filenames such as
`cluster_assignments.csv` and `run_manifest.json`. Canonical archived artifact
names must first be staged under their logical names using the result provenance;
never rename historical archives in place merely to satisfy this scorer.

`--out` is an explicitly requested new evaluation file. Do not overwrite a saved
historical evaluation. Missing optional artifacts change the fraction of rubric
weight scored, so report `weight_scored` alongside any newly produced score.

## Evaluation boundary

The scorer evaluates supplied task outputs; it does not rerun historical analyses
or establish scientific validity. Keep any newly produced evaluation separate
from saved historical metrics.
