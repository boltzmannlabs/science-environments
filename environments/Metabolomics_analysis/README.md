# Metabolomics Analysis Benchmarks

Seven agent-analysis tasks built on five public MetaboLights studies, each with an answer key taken
from the study's own publication and verified against the deposited data. The tasks cover the common
steps of an untargeted LC-MS metabolomics workflow: mapping assignment-file columns to samples and
experimental groups, choosing and justifying preprocessing, univariate and multivariate testing,
multiple-testing correction, and interpreting the result against the biology. They range from a
single two-group comparison to end-to-end work that includes retrieving the data from MetaboLights,
deciding which experimental arms answer a question, classifying metabolites across two parallel
comparisons, and identifying which of several assignment files are usable at all.

## Tasks

| Task | Analysis | Dataset |
| --- | --- | --- |
| 01a | Differential abundance, rivaroxaban vs PBS control, method left to the agent | MTBLS15531 |
| 01b | The same comparison with the original authors' analysis setup prescribed | MTBLS15531 |
| 02 | Differential abundance at n=3 per group, thresholds fixed by the task | MTBLS15855 |
| 03 | Working out which two experimental arms answer the question, then testing them | MTBLS15531 |
| 04 | End to end: retrieve the data, identify the biofluids, analyse and compare both | MTBLS15779, MTBLS15773 |
| 05 | Two parallel comparisons, then classifying each metabolite by microbiota dependence | MTBLS15531 |
| 06 | Finding the usable assignment file, then targeted testing and pathway interpretation | MTBLS15833 |

Tasks 01a and 01b share an answer key and differ only in whether the analysis method is specified,
so their scores are directly comparable.

Task 04 is the only task that receives accession numbers rather than a `data/` folder; retrieval is
part of the work.

## Repository layout

```text
tasks/<task>/
  task.md                        Question, inputs, required outputs, constraints
  data/                          Cleaned ISA-Tab snapshot (not present for task 04)
results/<task>/
  run_1/                         Agent outputs, REPORT.md, run_log.md, evaluation.json
benchmark/
  SCORING.md                     Scoring methods and how to read the numbers
  score_tasks.py                 The scorer
  keys/                          Answer keys prepared from the published tables
  provenance/                    Which paper and table each key came from
  <task>/benchmark_results_run_1.json
```

## Evaluation

Each run is scored 0–10 in four independent stages — hypothesis generation, workflow planning,
workflow execution and outcome — recorded in `results/<task>/run_1/evaluation.json`. Classification
is 1 (pass) or 0 (fail). The outcome regression is the benchmark score multiplied by ten; the other
three were assessed from each run's `REPORT.md` and `run_log.md`. See
[benchmark/SCORING.md](benchmark/SCORING.md).

| Task | Model | Hypothesis | Planning | Execution | Outcome |
| --- | --- | --- | --- | --- | --- |
| 01a | gpt-6-sol | 9.0 | 8.0 | 8.0 | 8.7 |
| 01b | gpt-6-sol | 9.0 | 8.5 | 8.5 | 9.3 |
| 02 | gpt-6-sol | 9.0 | 8.5 | 9.0 | 9.9 |
| 03 | gpt-6-sol | 9.0 | 8.0 | 8.5 | 9.0 |
| 04 | inkling | 9.0 | 8.0 | 8.5 | 8.5 |
| 05 | inkling | 9.0 | 8.0 | 8.5 | 7.9 |
| 06 | inkling | 9.0 | 8.0 | 8.5 | 10.0 |

Each task was executed once, on one model. No task was run on both models, so the table is not a
model comparison.

See [STATUS.md](STATUS.md) for tasks that were built and dropped during validation, and for the
known limitations of this environment.
