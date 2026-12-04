# Results — task records and benchmark executions

Task records use `results/00N_<application>/Run-<number>_<YYYY-MM-DD>/`.
All 13 task records carry `Run-2_2026-11-12`; the first knockout execution is
`Run-1_2026-11-10`; the seven completed benchmark packages are `Run-4_2026-11-12`.
Campaign numbers are preserved, not reassigned per task. See
[history and evidence availability](HISTORY.md) for the full mapping, including where
the Run-1 to Run-3 benchmark evidence sits.

Each Run-2 record includes `REPORT.md`, `provenance.json`, the actual
`00_inputs/requirement_brief.json`, and `large_artifact_index.json`. These lightweight
records are eligible for Git tracking. Raw `artifacts/` and reference data remain
local and ignored; the source handles in provenance identify their origin.
The example outputs were copied, not rerun, when these records were created.

| Task | Evidence status (Run-2 record) | Result | Run-by-run comparison |
| --- | --- | --- | --- |
| 001 general | SHARED_COMPONENT_BENCHMARKS | [Report](001_general/Run-2_2026-11-12/REPORT.md) | [Run-1 → Run-4](../benchmark/001_crispr_design_general/README.md#run-history-and-comparison) |
| 002 knockout_gene_disruption | FRESH_CAS9_COMPONENT_EVALUATION | [Report](002_knockout_gene_disruption/Run-2_2026-11-12/REPORT.md) | [Run-1 → Run-4](../benchmark/002_crispr_knockout/README.md#run-history-and-comparison) |
| 003 therapeutic_in_vivo_editing | SPECIFICITY_COMPONENT_ONLY | [Report](003_therapeutic_in_vivo_editing/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-4](../benchmark/003_crispr_therapeutic-in-vivo/README.md#run-history-and-comparison) |
| 004 variant_correction_precision_repair | MATCHED_MODEL_COMPONENT_EVALUATIONS | [Report](004_variant_correction_precision_repair/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-4](../benchmark/004_crispr_variant-correction/README.md#run-history-and-comparison) |
| 005 base_editing | FRESH_BE4_EFFICIENCY_EXTERNAL_TEST | [Report](005_base_editing/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-4](../benchmark/005_crispr_base-editing/README.md#run-history-and-comparison) |
| 006 prime_editing | FRESH_MATCHED_HELDOUT_OUTCOME_EVALUATIONS | [Report](006_prime_editing/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-4](../benchmark/006_crispr_prime-editing/README.md#run-history-and-comparison) |
| 007 crispr_regulation | CRISPRI_WINDOW_COMPONENT_TEST_ONLY | [Report](007_crispr_regulation/Run-2_2026-11-12/REPORT.md) | [Run-2; no later measurement](../benchmark/007_crispr_regulation/README.md#run-history-and-comparison) |
| 008 epigenome_editing | BLOCKED_MATCHED_EPIGENETIC_ENDPOINT | [Report](008_epigenome_editing/Run-2_2026-11-12/REPORT.md) | [Blocked in every run](../benchmark/008_crispr_epigenome-editing/README.md#run-history-and-comparison) |
| 009 rna_targeting_cas13 | COMPLETED_QUALIFIED_RFCOMBINED_REIMPLEMENTATION | [Report](009_rna_targeting_cas13/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-4](../benchmark/009_crispr_rna-targeting-cas13/README.md#run-history-and-comparison) |
| 010 diagnostics_pathogen | REVIEW_ONLY_INCOMPLETE_METRIC_REPLAY | [Report](010_diagnostics_pathogen/Run-2_2026-11-12/REPORT.md) | [Run-2 → Run-3](../benchmark/010_crispr_diagnostics/README.md#run-history-and-comparison) |
| 011 library_screen_design | SHARED_GUIDE_METRICS_NOT_SCREEN_VALIDATION | [Report](011_library_screen_design/Run-2_2026-11-12/REPORT.md) | [Run-1 → Run-4](../benchmark/011_crispr_library-screen-design/README.md#run-history-and-comparison) |
| 012 plant_genome_editing | PLANT_ASSAY_MATCHED_AUTHOR_SCORE_REPLAY | [Report](012_plant_genome_editing/Run-2_2026-11-12/REPORT.md) | [Run-2; no later measurement](../benchmark/012_crispr_plant-editing/README.md#run-history-and-comparison) |
| 013 microbial_crispr_design | BACTERIAL_PHENOTYPE_AUTHOR_SCORE_REPLAY | [Report](013_microbial_crispr_design/Run-2_2026-11-12/REPORT.md) | [Run-2; no later measurement](../benchmark/013_crispr_microbial/README.md#run-history-and-comparison) |

The status column is the label recorded with each Run-2 report. One label changed later:
for task 010 the replay that was incomplete in Run-2 was completed as a numeric
author-score replay in Run-3. Run-3 did not create new task records; it re-executed
metrics on Run-2's predictions.

The first knockout run has a retained
[stage-1 record](002_knockout_gene_disruption/Run-1_2026-11-10/run_record_stage1.json)
and input snapshots. Its large stage-1 artifacts are local; stage-2 outputs are absent.
See [runtime contracts](../src/CONTRACTS.md) for validation limitations.

Seven completed benchmark execution packages live under
[benchmarks/](benchmarks/README.md), with definitions, the run lineage and the
comparison tables in [benchmark/](../benchmark/README.md). The earlier Run-1 to Run-3
benchmark evidence is preserved in the
[historical archive](HISTORY.md#historical-archive).

No full application or experimental validation is established; `best_design=null`
and draft gates remain draft. [Task evidence](../tasks/README.md) distinguishes
shared benchmarks, component tests, replays and blocked endpoints.
