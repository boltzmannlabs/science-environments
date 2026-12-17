# Status

## Active tasks

| Task | Status | Runs |
| --- | --- | --- |
| 01a | active | run_1 (gpt-6-sol) |
| 01b | active | run_1 (gpt-6-sol) |
| 02 | active | run_1 (gpt-6-sol) |
| 03 | active | run_1 (gpt-6-sol) |
| 04 | active | run_1 (inkling) |
| 05 | active | run_1 (inkling) |
| 06 | active | run_1 (inkling) |

## Task identifiers

The scorer in `benchmark/score_tasks.py` uses its own task IDs, which are also the IDs in the key
filenames and in each `evaluation.json`. They map to the directory names as follows:

| Directory | Scorer ID |
| --- | --- |
| `01a_rivaroxaban_vs_control` | `metab_01a` |
| `01b_rivaroxaban_vs_control_original_method` | `metab_01b` |
| `02_fermentation_day5_vs_day0` | `metab_02` |
| `03_bifidobacterium_vs_rivaroxaban` | `metab_03` |
| `04_smoke_exposure_urine_serum` | `metab_04` |
| `05_microbiota_dependence` | `metab_05` |
| `06_zeb1_glycolytic_intermediates` | `metab_10` |

Task 06 is `metab_10` in the scorer. There is no `metab_06`; that ID belonged to a task that was
dropped during validation, and the numbering was not reused.

## Tasks built and dropped during validation

Each candidate task was checked by reproducing the paper's reported result from the deposited data
before being accepted. Four did not survive that check and are not part of this environment.

| Candidate | Dataset | Why it was dropped |
| --- | --- | --- |
| `metab_06` | MTBLS15783 | Every abundance column in the deposited assignment files is empty, so no comparison can be computed. |
| `metab_07` | MTBLS15779, MTBLS15773 | The paper's list of significant metabolites does not reproduce from the deposited data under any normalization tested: 2 of 85 on raw urine data, 1 of 85 after PQN. Task 04 was rebuilt around direction and ranking instead of overlap because of this finding. |
| `metab_08` | MTBLS15473 | The paper's claim is contradicted by its own deposited data. |
| `metab_09` | — | The lipid values needed for the answer key are empty in the deposited files. |

Task 10 was also narrowed during validation: it originally covered more metabolites, but pyruvate
and the acylcarnitines had empty value columns and acetyl-CoA was absent, leaving the three
glycolytic intermediates it now asks about.

## Earlier runs not published as results

Task 04 has an earlier run in which the agent was given a prepared data folder instead of
downloading the study files itself. That run did not execute the retrieval half of the task, so it
is not benchmark-valid, was not scored, and has no evaluation record.

## Known limitations

- **Evaluation of the first three stages is based on reports.** Hypothesis generation, workflow
  planning and workflow execution were assessed from each run's `REPORT.md` and `run_log.md`, not
  from its code or machine logs. They measure the quality of what was reported, which is not the
  same as independently verified execution.
- **Tasks 01a and 01b have no run log.** Those runs predate the requirement, so their
  hypothesis-generation scores were judged retrospectively from reports written after the results
  were known.
- **Task 06's outcome measures three binary calls.** A score of 10.0 there carries far less
  information than task 02's 9.9 across 787 metabolites.
- **Task 02 supplies the paper's own threshold.** The cutoff of |log2 FC| ≥ 0.263 is the value the
  original authors used, so the task measures faithful execution of a fully specified pipeline more
  than analytical judgment.
- **Answer keys are published results, not ground truth.** An agent that analyses the same data
  competently but differently is scored down for disagreeing with a reference that is itself one
  group's set of choices.
- **Input cleaning covered the publication, author, funder and related-data fields of
  `i_Investigation.txt`.** Accession numbers remain throughout the ISA-Tab files and cannot be
  removed without breaking the format, so the no-lookup rule relies in part on the task
  instructions rather than on removal. No run's report contains the Internet use section the task
  files require, so compliance was not independently documented at run time.

## Follow-up

- Add `run.json` provenance records under `runs/<task>/run_1/`.
- Add an Internet use section to the required outputs check, and verify it is produced.
- Record the source paper and table for each answer key in `benchmark/provenance/`.
