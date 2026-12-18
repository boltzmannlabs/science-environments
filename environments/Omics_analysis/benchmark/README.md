# Evaluator-only benchmark materials

- `definitions/<task>/METHODS.md`: preserved historical protocol; tasks 01–04 also have `task_spec.json` rubrics.
- `reference_data/<task>/`: reference labels and published supplementary data, kept separate from agent inputs.
- `evaluation/README.md`: evaluation execution guide.
- Where present, historical evaluation outputs are under each result package's `evaluation/historical_metrics.json` with result provenance and run identity.

Current evaluator scripts are indexed here:

| Tasks | Evaluator scripts |
|---|---|
| TASK-001–TASK-004 | [`score.py`](evaluation/pbmc3k_benchmark/score.py) |
| TASK-005 | [`compare_kang.py`](evaluation/TASK-005-single-cell-stimulation-response/compare_kang.py) |
| TASK-006 | [`compare_paul.py`](evaluation/TASK-006-myeloid-progenitor-lineages/compare_paul.py) |
| TASK-007 | [`compare_melanoma.py`](evaluation/TASK-007-melanoma-tumor-ecosystem/compare_melanoma.py) |
| TASK-008 | [`compare_dlpfc.py`](evaluation/TASK-008-dlpfc-spatial-domain-identification/compare_dlpfc.py) |
| TASK-009 | [`baseline_gluco.py`](evaluation/TASK-009-glucocorticoid-response-bulk-rnaseq/baseline_gluco.py), [`compare_gluco.py`](evaluation/TASK-009-glucocorticoid-response-bulk-rnaseq/compare_gluco.py), [`compare_gluco_ref.py`](evaluation/TASK-009-glucocorticoid-response-bulk-rnaseq/compare_gluco_ref.py), [`score_gluco.py`](evaluation/TASK-009-glucocorticoid-response-bulk-rnaseq/score_gluco.py) |
| TASK-010 | [`score_lps.py`](evaluation/TASK-010-macrophage-lps-bulk-rnaseq/score_lps.py) |

The methods files preserve historical protocol wording and filenames. Consult [migration_map.json](../migration_map.json) for migrated paths. Reference agreement is not biological ground truth. Do not expose references or evaluators to task-solving agents.

PBMC scorer modules have been repaired for mislabeled contents. The original report grader implementation is unavailable, so the report-dependent section is not scored. Task 04 has matched benchmark re-scores for Run 1 and Run 2 using the five available sections; Run 1's section values reproduce its saved historical values. The original full Run 1 result remains unchanged. Task 01's QC-only rubric is unaffected. Other comparators accept explicit positional paths; use paths from result provenance and the reference inventory.
