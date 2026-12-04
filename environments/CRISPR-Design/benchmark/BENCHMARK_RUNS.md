# Benchmark runs — lineage, run-to-run comparison and traceability

This is the run registry for the CRISPR-Design benchmarks. It answers three questions:

1. **Lineage** — what did each run do, what was wrong with it, and why was the next run needed?
2. **Comparison** — how does the active run (Run-4) compare with the published references and with every earlier run?
3. **Traceability** — where is each execution's task, configuration, run metadata and result?

Per-benchmark scope and limits are in [Per-benchmark scope and limitations](#per-benchmark-scope-and-limitations).
Per-task comparisons, including the five tasks without a completed evaluation, are in the
[task benchmark pages](README.md#task-benchmarks). A completed model benchmark is not
validation of the full design application or experimental safety.

## How to read a run number

Run numbers identify campaigns, not per-task retries. Moving or renaming files does not
create a run.

| Run | Date | Campaign | Status |
| --- | --- | --- | --- |
| Run-1 | 2026-11-10 | First execution: one knockout workflow and one benchmark | Historical |
| Run-2 | 2026-11-12 | Validated benchmark campaign; example records for all 13 tasks | Historical; evidence retained |
| Run-3 | 2026-11-12 | Metric re-execution on Run-2's retained predictions | Historical |
| Run-4 | 2026-11-12 | Completed-only publication with fresh native inference retries | **Active** |

Three things follow from this and are easy to misread:

- **Run-4 is not "Run-2 and Run-3 improved".** Its scientific configuration is identical to
  Run-2's; its point estimates are identical to Run-2's and Run-3's. What Run-4 adds is
  repeat inference, verified identical, and a registry that contains only completed
  native-model evaluations.
- **Run-4 covers seven evaluations, not thirteen tasks.** For tasks 007, 008, 010, 012 and
  013 the latest evidence is Run-2 or Run-3, and it is not native inference or is blocked.
- **The earlier runs are the evidence, not a draft.** Run-2 holds the fresh inference and
  protocols; Run-3 holds the cluster-aware intervals and the paired model comparison. Both
  are preserved, hash-verified, under
  [execution_history/](../execution_history/before_completed_only_20261112T061830Z/README.md).

**Iteration contract.** A run is compared against the published reference and against every
earlier run of the same benchmark. A value is compared across runs only when the cohort,
endpoint and panel definition match; otherwise the comparison is marked as not available.
Repeated use of the same measured labels is reproducibility evidence, not an independent
replication. A later run supersedes an earlier one only for the evaluations it re-executed.

## Run lineage

Each run states its configuration delta against the run before it and the drawbacks that
were found in it. This section is rendered from [run_registry.json](run_registry.json).

<!-- BEGIN run_comparison:run_lineage -->
| Run | Date | Title | Status |
| --- | --- | --- | --- |
| Run-1_2026-11-10 | 2026-11-10 | First execution: knockout workflow and first benchmark | HISTORICAL |
| Run-2_2026-11-12 | 2026-11-12 | Validated benchmark campaign and per-task example records | HISTORICAL |
| Run-3_2026-11-12 | 2026-11-12 | Measured-label metric execution on retained predictions | HISTORICAL |
| Run-4_2026-11-12 | 2026-11-12 | Completed-only publication with fresh native inference retries | ACTIVE |

### Run-1: First execution: knockout workflow and first benchmark

|  |  |
| --- | --- |
| Purpose | Execute the task-002 knockout workflow end to end on KIF11 and run the first on-target benchmark against a published cohort. |
| Config delta vs the prior run | Not applicable: this is the first run. |
| What ran | Stage 1 of the knockout workflow (8,421 NGG windows enumerated; 227 coding-valid guides scored on 6 endpoints: RuleSet1, RuleSet3-Sequence-Hsu2013, CRISPRater, CRISPRscan T7-context, CRISPRon, Lindel frameshift) and stage 2 (Bowtie off-target search, CFD, DRAFT gates, R2/R3 ranking; outputs not retained). One benchmark: the Xiang-2021 TRAP12K Day10+dox cohort (n = 11,461) scored with four frozen endpoints and a blind label join. |
| Status | HISTORICAL |
| Addressed by | Run-2_2026-11-12 |

**Drawbacks**

- One benchmark only: 1 of 5 pre-registered slots executed, on a single cohort; 12 of 13 tasks had no benchmark (first-runs report, section 5).
- Training exposure was not controlled: CRISPRon was scored on a library in its own training data and RS3 on possibly exposed data; exact training-sequence overlap was not quantified (benchmark README, exposure disclosure).
- nDCG@20 is degenerate at this cohort size: the top 20 of about 11.5k guides is 0.17% of the cohort, and even the replicate arm does not recover it (benchmark README).
- The Day8-versus-Day10 replicate concordance (0.6149) was presented as the assay's upper bound; Run-2 records that it is not a predictor ceiling (first-runs report section 4; Run-2 report section 1).
- A first-pass label misread (GEO read-count columns are QC statistics, not editing rates; |rho| about 0.09 for every endpoint) was corrected to the paper-supplementary total_indel_eff (first-runs report, issue 5).
- Stage-2 workflow outputs (off-target sites, gate log, ranked shortlist, alignments, stage-2 record) were not retained; tests/test_first_run.py passes 3 of 8 checks on the retained record (see src/CONTRACTS.md, artifact retention).

**Evidence**: [run_record_stage1.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/run_record_stage1.json) · [requirement_brief.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/00_inputs/requirement_brief.json) · [thresholds.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/00_inputs/thresholds.json) · [REPORT_2026-11-10_first-runs.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md) · [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md) · [benchmark_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/benchmark_metrics.json) · [WORKFLOW.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/WORKFLOW.py) · [benchmark_joined_authoritative.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/benchmark_joined_authoritative.csv)

### Run-2: Validated benchmark campaign and per-task example records

|  |  |
| --- | --- |
| Purpose | Model-specific native evaluations on official splits with training exclusions, a coverage matrix for all 13 modalities, and computational example records for every task. |
| Config delta vs the prior run | Six author-defined held-out Cas9 cohorts with exact-20mer training exclusions across four models replace the single exposed Xiang cohort; a deduplicated panel is reported alongside the source-weighted replay; within-gene rank loss and an explicitly defined nDCG@20 replace the degenerate nDCG. Seven further endpoint families were added (CFD specificity, BE-Hive BE4, PRIDICT2.0, DeepPrime, Cas13 RFcombined, a CRISPRi window component test, author-score replays for diagnostics, plant and microbial) plus example records for all 13 tasks. |
| What ran | Fresh native inference for RS3 Sequence, CRISPRon v1, CFD2016, BE-Hive BE4, PRIDICT2.0, DeepPrime base and 1,000 Cas13 RFcombined refits; author-score replays for DeepSpCas9, Rule Set 2, EasyDesign, plant and microbial; one geometric component test (CRISPRi TSS window); 13 task example records. |
| Status | HISTORICAL |
| Addressed by | Run-3_2026-11-12 |

**Drawbacks**

- Two Cas9 row weightings were reported side by side without a designated primary panel: the source-faithful replay keeps duplicate join keys (27,187 dataset observations) while the deduplicated panel has 26,915 (cas9_source_multiplicity_audit.json; Run-3 protocol names the deduplicated panel as primary).
- Intervals were guide-row bootstraps; gene- or target-clustered uncertainty and paired model differences on identical rows were not computed (cas9_metric_definitions.json).
- Fresh inference, author-score replays, a component-only test and blocked endpoints shared one tree, and superseded variants were stored next to the current authorities: specificity V1 (strict > 0.1%), the Cas13 globally-scaled pilot and the pooled-gene microbial first pass (Run-2 report, reproducibility section).
- In the deduplicated Cas9 table the CRISPRon column is an author-score replay, while the fresh-inference values sit in a separate file (CRISPRon_fresh_external_panel_metrics.csv).
- The diagnostics replay was incomplete: nonnumeric dash tokens were encountered, the edited script was not rerun, and no diagnostic number was accepted (task 010 Run-2 record).
- Each task's benchmark page was a pointer into the shared campaign, without a run-to-run comparison table.
- Fresh inference was executed once; no repeat inference showed that the predictions reproduce.

**Evidence**: [Run-2_2026-11-12](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12) · [REPORT.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) · [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/README.md) · [WORKFLOWS_AND_VALIDATION.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/WORKFLOWS_AND_VALIDATION.md) · [modality_performance_coverage_matrix.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/modality_performance_coverage_matrix.csv) · [task_execution_status.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/task_execution_status.csv) · [integration_validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/integration_validation.json) · [PROVENANCE.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/PROVENANCE.json) · [PROVENANCE.sha256](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/PROVENANCE.sha256) · [EXTERNAL_ARTIFACT_INDEX.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/EXTERNAL_ARTIFACT_INDEX.json) · [cas13_completion_verification.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/cas13_completion_verification.json) · [protocols](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols) · [scripts](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts) · [reports](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports)

### Run-3: Measured-label metric execution on retained predictions

|  |  |
| --- | --- |
| Purpose | Re-execute the metrics on Run-2's retained predictions with clustered uncertainty, paired model comparisons and a publication-comparability ledger. |
| Config delta vs the prior run | No new model inference and no new designs. Changes are metric-level: the deduplicated common prediction keys become the primary Cas9 panel; 1,000 percentile resamples with seed 20261112 using gene or target clusters where defined; paired RS3-minus-CRISPRon differences on identical rows; a per-publication comparability ledger; the diagnostics replay completed as a numeric-only author-score replay on common rows. Frozen in protocols/evaluation.json. |
| What ran | Metric re-execution for 18 correlation rows (Cas9 12, BE-Hive 1, DeepPrime 1, PRIDICT2.0 4), 6 paired Cas9 differences, the CFD specificity panel, the Cas13 refit distribution and 12 diagnostics rows. The first attempt failed at result serialization and was rerun under the same declared protocol. |
| Status | HISTORICAL |
| Addressed by | Run-4_2026-11-12 |

**Drawbacks**

- Metrics only: predictions were retained from Run-2, so Run-3 cannot by itself show that the native inference reproduces (Run-3 report, what executed).
- Still a mixed publication: author-score replays (diagnostics, plant, microbial), the component-only CRISPRi test and the blocked epigenetic endpoint shared the registry with fresh-inference results, separated only by status labels.
- Fewer PRIDICT2.0 endpoints were reported than in Run-2 (the unedited fraction was dropped), and Run-2's guide-row intervals were replaced rather than shown alongside.
- Task 010's status changed from Run-2 to Run-3 (incomplete replay to completed numeric replay); a reader of the Run-2 page alone sees the outdated status.

**Evidence**: [Run-3_2026-11-12](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12) · [REPORT.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md) · [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/README.md) · [publication_comparability.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/publication_comparability.csv) · [evaluation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/evaluation.json) · [task_execution_status.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/task_execution_status.csv) · [validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/validation.json) · [execution_completed.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/execution_completed.json) · [input_provenance.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/input_provenance.json) · [publication_label_benchmark.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py) · [attempt_1_failure.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/logs/attempt_1_failure.json) · [attempt_2.log](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/logs/attempt_2.log) · [measured_label_correlations.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/measured_label_correlations.csv) · [Cas9_paired_differences.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/Cas9_paired_differences.csv) · [specificity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/specificity.json) · [cas13_refit_comparison.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/cas13_refit_comparison.json) · [diagnostic_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/diagnostic_metrics.csv) · [diagnostic_missingness.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/diagnostic_missingness.csv)

### Run-4: Completed-only publication with fresh native inference retries

|  |  |
| --- | --- |
| Purpose | Publish only completed native-model/endpoint evaluations, and show by repeat inference that the published predictions reproduce. |
| Config delta vs the prior run | No scientific change: the same features, weights, splits and seeds, with only the output root redirected (retry scope record). Five models were re-inferred natively (RS3 Sequence, BE-Hive BE4, PRIDICT2.0, DeepPrime, CFD2016) and their predictions verified identical to Run-2 at saved precision; CRISPRon v1 and RFcombined were retained from their completed native runs. Only completed evaluations entered the active registry; the Run-1 to Run-3 evidence was moved out of it. |
| What ran | Five fresh native inference retries, all exit code 0; metric files regenerated; 48 copied artifacts bound by SHA-256. Attempts to complete the CRISPRi/a model (environment created; full hg19/K562 chromatin inputs unavailable) and the CRISPRoff endpoint (series metadata retrieval failed) were not admitted. |
| Status | ACTIVE |

**Drawbacks**

- Five tasks have no completed evaluation in the active registry: 007, 008, 010, 012 and 013. Their latest evidence is Run-2 or Run-3 and is not native inference, or is blocked.
- CRISPRon v1 and RFcombined were not re-inferred in this run; their Run-4 packages carry the earlier native execution.
- Reruns use the same measured labels: this is reproducibility evidence, not an independent replication.
- The Run-4 reports state scope and limits but not the earlier runs or why they were replaced; the lineage is recorded in the run registry.

**Evidence**: [benchmarks](../results/benchmarks) · [README.md](../results/benchmarks/README.md) · [PROVENANCE.json](../results/benchmarks/PROVENANCE.json) · [PROVENANCE.sha256](../results/benchmarks/PROVENANCE.sha256) · [completed_benchmarks.json](completed_benchmarks.json) · [completed_benchmarks.csv](completed_benchmarks.csv)
<!-- END run_comparison:run_lineage -->

## Run-4 against every prior run

Spearman ρ [95% CI]. One row per correlation that the active registry reports. Run-2's
value is taken on the same cohort and endpoint; for Cas9 that is the deduplicated panel.
Generated from [run_comparison.csv](run_comparison.csv).

<!-- BEGIN run_comparison:run4_vs_prior -->
| Benchmark | Model | Cohort | Endpoint | n | Run-2 | Run-3 | Run-4 | Run-4 vs Run-3 | Run-4 vs Run-2 | Δ Run-4 − Run-2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cas9 | RS3 Sequence | Aguirre2016 | official processed sgRNA activity | 7,716 | 0.5510 [0.5350, 0.5673] | 0.5510 [0.5358, 0.5665] | 0.5510 [0.5358, 0.5665] | identical | identical | +0.0000 |
| cas9 | RS3 Sequence | Behan2019 | official processed sgRNA activity | 6,974 | 0.2659 [0.2428, 0.2890] | 0.2659 [0.2419, 0.2872] | 0.2659 [0.2419, 0.2872] | identical | identical | +0.0000 |
| cas9 | RS3 Sequence | Chari2015 | official processed sgRNA activity | 1,129 | 0.4362 [0.3883, 0.4785] | 0.4362 [0.3861, 0.4817] | 0.4362 [0.3861, 0.4817] | identical | identical | +0.0000 |
| cas9 | RS3 Sequence | Kim2019_test | official processed sgRNA activity | 518 | 0.7890 [0.7480, 0.8240] | 0.7890 [0.7506, 0.8241] | 0.7890 [0.7506, 0.8241] | identical | identical | +0.0000 |
| cas9 | RS3 Sequence | Koike-Yusa2014 | official processed sgRNA activity | 6,666 | 0.4160 [0.3954, 0.4361] | 0.4160 [0.3956, 0.4367] | 0.4160 [0.3956, 0.4367] | identical | identical | +0.0000 |
| cas9 | RS3 Sequence | Shalem2014 | official processed sgRNA activity | 3,912 | 0.2658 [0.2363, 0.2950] | 0.2658 [0.2375, 0.2954] | 0.2658 [0.2375, 0.2954] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Aguirre2016 | official processed sgRNA activity | 7,716 | 0.5390 [0.5227, 0.5558] | 0.5390 [0.5225, 0.5537] | 0.5390 [0.5225, 0.5537] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Behan2019 | official processed sgRNA activity | 6,974 | 0.2228 [0.1984, 0.2456] | 0.2228 [0.2002, 0.2466] | 0.2228 [0.2002, 0.2466] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Chari2015 | official processed sgRNA activity | 1,129 | 0.4754 [0.4280, 0.5180] | 0.4754 [0.4255, 0.5219] | 0.4754 [0.4255, 0.5219] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Kim2019_test | official processed sgRNA activity | 518 | 0.8970 [0.8761, 0.9143] | 0.8970 [0.8774, 0.9132] | 0.8970 [0.8774, 0.9132] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Koike-Yusa2014 | official processed sgRNA activity | 6,666 | 0.4237 [0.4052, 0.4446] | 0.4237 [0.4028, 0.4432] | 0.4237 [0.4028, 0.4432] | identical | identical | +0.0000 |
| cas9 | CRISPRon v1 | Shalem2014 | official processed sgRNA activity | 3,912 | 0.2593 [0.2294, 0.2907] | 0.2593 [0.2318, 0.2869] | 0.2593 [0.2318, 0.2869] | identical | identical | +0.0000 |
| be_hive | BE-Hive efficiency | HEK293T BE4 external disease library | normalized logit any-edit efficiency Y | 9,975 | 0.1658 [0.1459, 0.1846] | 0.1658 [0.1461, 0.1855] | 0.1658 [0.1461, 0.1855] | identical | identical | +0.0000 |
| pe_pridict2 | PRIDICT2.0 | Library-Diverse HEK | averageedited | 22,619 | 0.9056 [0.9034, 0.9080] | 0.9056 [0.9027, 0.9082] | 0.9056 [0.9027, 0.9082] | identical | identical | +0.0000 |
| pe_pridict2 | PRIDICT2.0 | Library-Diverse HEK | averageunintended | 22,619 | 0.3158 [0.3037, 0.3275] | 0.3158 [0.3023, 0.3292] | 0.3158 [0.3023, 0.3292] | identical | identical | +0.0000 |
| pe_pridict2 | PRIDICT2.0 | Library-Diverse K562 | averageedited | 22,752 | 0.8081 [0.8035, 0.8130] | 0.8081 [0.8027, 0.8132] | 0.8081 [0.8027, 0.8132] | identical | identical | +0.0000 |
| pe_pridict2 | PRIDICT2.0 | Library-Diverse K562 | averageunintended | 22,752 | 0.2741 [0.2619, 0.2871] | 0.2741 [0.2612, 0.2878] | 0.2741 [0.2612, 0.2878] | identical | identical | +0.0000 |
| pe_deepprime | DeepPrime base | HEK293T PE2 conventional scaffold fixed test | measured PE efficiency | 28,883 | 0.8615 [0.8564, 0.8664] | 0.8615 [0.8568, 0.8661] | 0.8615 [0.8568, 0.8661] | identical | identical | +0.0000 |
<!-- END run_comparison:run4_vs_prior -->

Reading the table:

- **Run-4 equals Run-3 on every row**, in value and in interval. Run-4 regenerated the
  metric layer on predictions that it had re-inferred and verified identical to Run-2's.
- **Run-4's point estimates equal Run-2's.** What changed between Run-2 and Run-3 is the
  interval, not the estimate: intervals were re-executed with a fixed seed, and with gene
  or target clusters wherever such clusters are defined.
- The differences between Run-2's two Cas9 row weightings are tabulated on the
  [task 002 page](002_crispr_knockout/README.md#2-results-across-runs); they come from
  duplicate join keys, not from the models.
- Not in this table, because they are not correlations: the specificity panel
  ([task 003](003_crispr_therapeutic-in-vivo/README.md#2-results-across-runs)), the Cas13
  refit distribution ([task 009](009_crispr_rna-targeting-cas13/README.md#2-results-across-runs)),
  and everything recorded for tasks without a completed evaluation
  ([007](007_crispr_regulation/README.md), [008](008_crispr_epigenome-editing/README.md),
  [010](010_crispr_diagnostics/README.md), [012](012_crispr_plant-editing/README.md),
  [013](013_crispr_microbial/README.md)).

## Traceability

Every benchmark execution is linked explicitly to its **task** (task definition), its
**configuration** (evaluation definition and captured protocol), its **run metadata**
(benchmark record, execution log, verification) and its **results** (report, metrics,
predictions). Both tables are rendered from [run_registry.json](run_registry.json), which
is the machine-readable form; `tests/test_run_traceability.py` checks that every linked
file exists.

### Active executions

The seven completed evaluations in the completed-only registry.

<!-- BEGIN run_comparison:traceability_active -->
| Execution | Tasks | Configuration | Run metadata | Results | Script |
| --- | --- | --- | --- | --- | --- |
| **RS3 Sequence held-out activity**<br>`run4-RS3_Sequence` | [001](../tasks/001_crispr_design_general.md)<br>[002](../tasks/002_crispr_knockout.md)<br>[011](../tasks/011_crispr_library-screen-design.md) | [definition](002_crispr_knockout/README.md#evaluation-001)<br>[source_cohort_protocol.json](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/source_cohort_protocol.json) · [source_replay_protocol.json](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/source_replay_protocol.json) · [model_identity.json](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/model_identity.json) | [benchmark_record.json](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/execution.log)<br>[execution.json](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/execution.json)<br>`fresh_native_verification.json` (external, SHA-256 7cb94e0d9900…) | [report](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/metrics.csv)<br>[predictions](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/predictions.csv) | [inference.py](../scripts/benchmarks/001_RS3_Sequence/inference.py) |
| **CRISPRon v1 external activity**<br>`run4-CRISPRon` | [001](../tasks/001_crispr_design_general.md)<br>[002](../tasks/002_crispr_knockout.md)<br>[011](../tasks/011_crispr_library-screen-design.md) | [definition](002_crispr_knockout/README.md#evaluation-002)<br>[protocol.json](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/protocol.json) | [benchmark_record.json](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/execution.log) | [report](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/metrics.csv) · [paired_Cas9_comparison.csv](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/paired_Cas9_comparison.csv) · [prior_metrics.csv](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/prior_metrics.csv)<br>[predictions](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/predictions.csv) | — |
| **CFD2016 experimentally assayed specificity**<br>`run4-CFD2016` | [002](../tasks/002_crispr_knockout.md)<br>[003](../tasks/003_crispr_therapeutic-in-vivo.md) | [definition](003_crispr_therapeutic-in-vivo/README.md#evaluation-003)<br>[protocol.json](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/protocol.json) | [benchmark_record.json](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/execution.log)<br>[execution.json](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/execution.json)<br>`fresh_native_verification.json` (external, SHA-256 7cb94e0d9900…) | [report](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md)<br>[metrics.json](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/metrics.json) · [recall_at_K.csv](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/recall_at_K.csv)<br>[predictions](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/predictions.csv) | [inference.R](../scripts/benchmarks/003_CFD2016/inference.R) |
| **BE-Hive BE4 any-edit efficiency**<br>`run4-BEHive_BE4` | [004](../tasks/004_crispr_variant-correction.md)<br>[005](../tasks/005_crispr_base-editing.md) | [definition](005_crispr_base-editing/README.md#evaluation-004)<br>[protocol.json](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/protocol.json) · [model_identity.json](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/model_identity.json) · [fresh_metric.json](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/fresh_metric.json) | [benchmark_record.json](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/execution.log)<br>[execution.json](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/execution.json)<br>`fresh_native_verification.json` (external, SHA-256 7cb94e0d9900…) | [report](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/metrics.csv)<br>[predictions](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/predictions.csv) | [inference.py](../scripts/benchmarks/004_BEHive_BE4/inference.py) |
| **PRIDICT2.0 published grouped OOF outcomes**<br>`run4-PRIDICT2` | [004](../tasks/004_crispr_variant-correction.md)<br>[006](../tasks/006_crispr_prime-editing.md) | [definition](006_crispr_prime-editing/README.md#evaluation-005)<br>[protocol.json](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/protocol.json) · [fold_identity.json](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/fold_identity.json) · [published_split_concordance.json](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/published_split_concordance.json) | [benchmark_record.json](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/execution.log)<br>[execution.json](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/execution.json)<br>`fresh_native_verification.json` (external, SHA-256 7cb94e0d9900…) | [report](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/metrics.csv) · [native_metrics.csv](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/native_metrics.csv)<br>[predictions](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/predictions.csv) | [inference.py](../scripts/benchmarks/005_PRIDICT2/inference.py) |
| **DeepPrime base fixed test**<br>`run4-DeepPrime_PE2` | [004](../tasks/004_crispr_variant-correction.md)<br>[006](../tasks/006_crispr_prime-editing.md) | [definition](006_crispr_prime-editing/README.md#evaluation-006)<br>[protocol.json](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/protocol.json) · [model_identity.json](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/model_identity.json) · [native_metrics.json](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/native_metrics.json) | [benchmark_record.json](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/execution.log)<br>[execution.json](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/execution.json)<br>`fresh_native_verification.json` (external, SHA-256 7cb94e0d9900…) | [report](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/metrics.csv)<br>[predictions](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/predictions.csv) | [inference.py](../scripts/benchmarks/006_DeepPrime_PE2/inference.py) |
| **RFcombined published-method refit evaluation**<br>`run4-RFcombined` | [009](../tasks/009_crispr_rna-targeting-cas13.md) | [definition](009_crispr_rna-targeting-cas13/README.md#evaluation-007)<br>[protocol.json](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/protocol.json) · [source_seed_schedule.csv](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/source_seed_schedule.csv) | [benchmark_record.json](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/benchmark_record.json)<br>[execution.log](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/execution.log) | [report](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md)<br>[metrics.csv](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/metrics.csv) · [independent_verification.json](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/independent_verification.json) · [leave_screen_out.csv](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/leave_screen_out.csv) | [inference.R](../scripts/benchmarks/007_RFcombined/inference.R) |
<!-- END run_comparison:traceability_active -->

### Earlier executions

Everything executed in Run-1 to Run-3, including superseded and rejected variants. These
are kept for the record and are not part of the active registry.

<!-- BEGIN run_comparison:traceability_history -->
| Execution | Run · status | Tasks | Configuration | Run metadata | Results | Script |
| --- | --- | --- | --- | --- | --- | --- |
| **Xiang-2021 clean-cohort on-target evaluation**<br>`run1-xiang2021` | Run-1<br>HISTORICAL | [002](../tasks/002_crispr_knockout.md) | [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md) | [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/README.md)<br>[benchmark_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/benchmark_metrics.json)<br>[benchmark_joined_authoritative.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/benchmark_joined_authoritative.csv) | [WORKFLOW.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/001_Xiang2021-clean-evaluation/WORKFLOW.py) |
| **Task 002 knockout workflow, stage 1 (KIF11)**<br>`run1-workflow-002` | Run-1<br>HISTORICAL | [002](../tasks/002_crispr_knockout.md) | [requirement_brief.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/00_inputs/requirement_brief.json) · [thresholds.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/00_inputs/thresholds.json) | [run_record_stage1.json](../results/002_knockout_gene_disruption/Run-1_2026-11-10/run_record_stage1.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/REPORT_2026-11-10_first-runs.md) | [run_002_knockout.R](../src/run_002_knockout.R) |
| **Cas9 activity: exact source-weighted replay and deduplicated panel**<br>`run2-cas9` | Run-2<br>HISTORICAL | [001](../tasks/001_crispr_design_general.md)<br>[002](../tasks/002_crispr_knockout.md)<br>[011](../tasks/011_crispr_library-screen-design.md) | [definition](002_crispr_knockout/README.md#evaluation-001)<br>[cas9_RS3.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas9_RS3.json) · [cas9_exact_source_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas9_exact_source_replay.json) · [cas9_metric_definitions.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas9_metric_definitions.json) · [RS3_inference_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/RS3_inference_identity.json) · [CRISPRon_external_panel.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/CRISPRon_external_panel.json) | [task_execution_status.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/task_execution_status.csv) · [integration_validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/integration_validation.json) · [cas9_reproduction_validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_reproduction_validation.json) · [cas9_source_replay_status.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_source_replay_status.json) · [cas9_source_multiplicity_audit.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_source_multiplicity_audit.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[cas9_exact_published_protocol_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_exact_published_protocol_metrics.csv) · [cas9_RS3_protocol_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_RS3_protocol_metrics.csv) · [CRISPRon_fresh_external_panel_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/CRISPRon_fresh_external_panel_metrics.csv) · [cas9_exact_source_within_gene_rank_loss.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas9_exact_source_within_gene_rank_loss.csv) | [freeze_cas9_cohorts.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/freeze_cas9_cohorts.py) · [rs3_fresh_inference.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/rs3_fresh_inference.py) · [verify_fresh_crispron.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/verify_fresh_crispron.py) · [evaluate_cas9_protocol.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_cas9_protocol.py) · [reproduce_exact_RS3_metric_protocol.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/reproduce_exact_RS3_metric_protocol.py) |
| **CFD2016 assayed-site panel, definition V1 (strict > 0.1%)**<br>`run2-specificity-v1` | Run-2<br>SUPERSEDED | [002](../tasks/002_crispr_knockout.md)<br>[003](../tasks/003_crispr_therapeutic-in-vivo.md) | [definition](003_crispr_therapeutic-in-vivo/README.md#evaluation-003)<br>[specificity_CFD.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/specificity_CFD.json) | [specificity_benchmark.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/specificity_benchmark.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[specificity_benchmark.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/specificity_benchmark.json) | [freeze_specificity_cohort.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/freeze_specificity_cohort.py) · [score_CFD.R](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/score_CFD.R) |
| **CFD2016 assayed-site panel, definition V2 (>= 0.1%, bulges excluded)**<br>`run2-specificity-v2` | Run-2<br>HISTORICAL | [002](../tasks/002_crispr_knockout.md)<br>[003](../tasks/003_crispr_therapeutic-in-vivo.md) | [definition](003_crispr_therapeutic-in-vivo/README.md#evaluation-003)<br>[specificity_CFD_v2.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/specificity_CFD_v2.json) · [specificity_data_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/specificity_data_identity.json) | [specificity_benchmark_source_concordant.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/specificity_benchmark_source_concordant.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[specificity_benchmark_source_concordant.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/specificity_benchmark_source_concordant.json) · [specificity_v2_per_guide_recall_at_K.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/specificity_v2_per_guide_recall_at_K.csv) | [evaluate_specificity.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_specificity.py) · [correct_specificity_source_scope.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/correct_specificity_source_scope.py) |
| **BE-Hive BE4 external-library any-edit efficiency**<br>`run2-be-hive` | Run-2<br>HISTORICAL | [004](../tasks/004_crispr_variant-correction.md)<br>[005](../tasks/005_crispr_base-editing.md) | [definition](005_crispr_base-editing/README.md#evaluation-004)<br>[BEHive_external_BE4.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/BEHive_external_BE4.json) · [BEHive_model_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/BEHive_model_identity.json) | [BEHive_external_efficiency_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/BEHive_external_efficiency_metrics.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[BEHive_external_efficiency_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/BEHive_external_efficiency_metrics.json) | [score_BEHive_legacy.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/score_BEHive_legacy.py) · [freeze_BEHive_external.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/freeze_BEHive_external.py) |
| **PRIDICT2.0 grouped out-of-fold outcomes**<br>`run2-pridict2` | Run-2<br>HISTORICAL | [004](../tasks/004_crispr_variant-correction.md)<br>[006](../tasks/006_crispr_prime-editing.md) | [definition](006_crispr_prime-editing/README.md#evaluation-005)<br>[PRIDICT2_evaluation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/PRIDICT2_evaluation.json) · [PRIDICT2_fold_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/PRIDICT2_fold_identity.json) · [PRIDICT2_official_split_workbook_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/PRIDICT2_official_split_workbook_identity.json) | [PRIDICT2_status.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/PRIDICT2_status.json) · [PRIDICT2_original_split_and_score_concordance.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/PRIDICT2_original_split_and_score_concordance.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[PRIDICT2_measured_label_OOF_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/PRIDICT2_measured_label_OOF_metrics.csv) · [PRIDICT2_target_cluster_confidence_intervals.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/PRIDICT2_target_cluster_confidence_intervals.csv) | [evaluate_PRIDICT2_OOF.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_PRIDICT2_OOF.py) · [freeze_PRIDICT2_folds.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/freeze_PRIDICT2_folds.py) · [verify_PRIDICT2_published_split_fidelity.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/verify_PRIDICT2_published_split_fidelity.py) |
| **DeepPrime base, official HEK293T/PE2 fixed test**<br>`run2-deepprime` | Run-2<br>HISTORICAL | [004](../tasks/004_crispr_variant-correction.md)<br>[006](../tasks/006_crispr_prime-editing.md) | [definition](006_crispr_prime-editing/README.md#evaluation-006)<br>[DeepPrime_base_heldout.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/DeepPrime_base_heldout.json) · [DeepPrime_inference_identity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/DeepPrime_inference_identity.json) | [DeepPrime_base_heldout_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/DeepPrime_base_heldout_metrics.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[DeepPrime_base_heldout_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/DeepPrime_base_heldout_metrics.json) | [evaluate_DeepPrime_test.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_DeepPrime_test.py) · [freeze_DeepPrime_heldout.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/freeze_DeepPrime_heldout.py) |
| **Cas13 RFcombined repeated hold-out, initial pilot**<br>`run2-cas13-pilot` | Run-2<br>REJECTED | [009](../tasks/009_crispr_rna-targeting-cas13.md) | [definition](009_crispr_rna-targeting-cas13/README.md#evaluation-007)<br>[cas13_rejected_pilot.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas13_rejected_pilot.json) | [cas13_rejected_pilot.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas13_rejected_pilot.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md) | — |
| **Cas13 RFcombined: 1,000 corrected refits and leave-screen-out**<br>`run2-cas13` | Run-2<br>HISTORICAL | [009](../tasks/009_crispr_rna-targeting-cas13.md) | [definition](009_crispr_rna-targeting-cas13/README.md#evaluation-007)<br>[cas13_RFcombined.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas13_RFcombined.json) · [cas13_recovered_seed_schedule.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas13_recovered_seed_schedule.csv) · [cas13_feature_preprocessing.rds](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/cas13_feature_preprocessing.rds) | [cas13_completion_verification.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/cas13_completion_verification.json) · [cas13_RFcombined_verified_summary.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas13_RFcombined_verified_summary.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[cas13_RFcombined_1000_resampling_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas13_RFcombined_1000_resampling_metrics.csv) · [cas13_RFcombined_leave_screen_out.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas13_RFcombined_leave_screen_out.csv) · [cas13_author_metric_reference.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/cas13_author_metric_reference.json) | [cas13_full_reproduction.R](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/cas13_full_reproduction.R) · [audit_cas13_source_correction.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/audit_cas13_source_correction.py) |
| **CRISPRi fixed TSS-window component test**<br>`run2-crispri-window` | Run-2<br>COMPONENT_ONLY | [007](../tasks/007_crispr_regulation.md) | [definition](007_crispr_regulation/README.md#evaluation-007-window)<br>[CRISPRi_window_component.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/CRISPRi_window_component.json) · [CRISPRi_recovered_split_schema.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/CRISPRi_recovered_split_schema.json) | [CRISPRi_component_phenotype_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/CRISPRi_component_phenotype_metrics.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[CRISPRi_component_phenotype_metrics.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/CRISPRi_component_phenotype_metrics.json) | [evaluate_CRISPRi_window_component.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/evaluate_CRISPRi_window_component.py) · [recover_crispria_original_splits.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/recover_crispria_original_splits.py) |
| **EasyDesign numeric-score replay (incomplete)**<br>`run2-diagnostics` | Run-2<br>INCOMPLETE | [010](../tasks/010_crispr_diagnostics.md) | [definition](010_crispr_diagnostics/README.md#evaluation-010)<br>[diagnostic_epigenetic_data_manifest.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/manifests/diagnostic_epigenetic_data_manifest.json) | [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-2_2026-11-12/README.md) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/010_diagnostics/Run-2_2026-11-12/README.md) | [replay_diagnostic_numeric_metrics.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_diagnostic_numeric_metrics.py) |
| **N. benthamiana assay-matched author-score replay**<br>`run2-plant` | Run-2<br>AUTHOR_SCORE_REPLAY | [012](../tasks/012_crispr_plant-editing.md) | [definition](012_crispr_plant-editing/README.md#evaluation-012)<br>[plant_metric_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/protocols/plant_metric_replay.json) | [plant_validation_status.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/plant_validation_status.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[plant_assay_matched_score_replay.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/plant_assay_matched_score_replay.csv) | [replay_plant_assay_metrics.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_plant_assay_metrics.py) |
| **MERF bacterial CRISPRi replay, pooled-gene first pass**<br>`run2-microbial-pooled` | Run-2<br>SUPERSEDED | [013](../tasks/013_crispr_microbial.md) | [definition](013_crispr_microbial/README.md#evaluation-013)<br>[bacterial_metric_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_metric_replay.json) | [bacterial_metric_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_metric_replay.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[bacterial_metric_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_metric_replay.json) | [replay_bacterial_gene_CV_metrics.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_bacterial_gene_CV_metrics.py) |
| **MERF bacterial CRISPRi replay, source-faithful gene-by-dataset aggregation**<br>`run2-microbial` | Run-2<br>AUTHOR_SCORE_REPLAY | [013](../tasks/013_crispr_microbial.md) | [definition](013_crispr_microbial/README.md#evaluation-013)<br>[bacterial_source_faithful_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_replay.json) | [bacterial_source_faithful_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_replay.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/REPORT.md)<br>[bacterial_source_faithful_gene_dataset_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_gene_dataset_metrics.csv) · [bacterial_source_faithful_replay.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/reports/bacterial_source_faithful_replay.json) | [replay_bacterial_source_aggregation.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/replay_bacterial_source_aggregation.py) |
| **CRISPRoff durable-silencing endpoint**<br>`run2-epigenome` | Run-2<br>BLOCKED | [008](../tasks/008_crispr_epigenome-editing.md) | [definition](008_crispr_epigenome-editing/README.md#evaluation-008)<br>[diagnostic_epigenetic_data_manifest.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/manifests/diagnostic_epigenetic_data_manifest.json) | [README.md](../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-2_2026-11-12/README.md) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/008_epigenome-editing/Run-2_2026-11-12/README.md) | [resolve_remaining_data_gaps.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/evidence/scripts/resolve_remaining_data_gaps.py) |
| **Measured-label metric execution on retained predictions**<br>`run3-measured-labels` | Run-3<br>HISTORICAL | [001](../tasks/001_crispr_design_general.md)<br>[002](../tasks/002_crispr_knockout.md)<br>[011](../tasks/011_crispr_library-screen-design.md)<br>[004](../tasks/004_crispr_variant-correction.md)<br>[005](../tasks/005_crispr_base-editing.md)<br>[006](../tasks/006_crispr_prime-editing.md) | [evaluation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/evaluation.json) · [publication_comparability.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/publication_comparability.csv) | [execution_completed.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/execution_completed.json) · [validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/validation.json) · [input_provenance.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/input_provenance.json) · [attempt_1_failure.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/logs/attempt_1_failure.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md)<br>[measured_label_correlations.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/measured_label_correlations.csv) · [Cas9_paired_differences.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/Cas9_paired_differences.csv) | [publication_label_benchmark.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py) |
| **CFD2016 panel: cluster interval recomputed**<br>`run3-specificity` | Run-3<br>HISTORICAL | [002](../tasks/002_crispr_knockout.md)<br>[003](../tasks/003_crispr_therapeutic-in-vivo.md) | [evaluation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/evaluation.json) | [validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/validation.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md)<br>[specificity.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/specificity.json) | [publication_label_benchmark.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py) |
| **Cas13 refit distribution recomputed**<br>`run3-cas13` | Run-3<br>HISTORICAL | [009](../tasks/009_crispr_rna-targeting-cas13.md) | [evaluation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/evaluation.json) | [validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/validation.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md)<br>[cas13_refit_comparison.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/cas13_refit_comparison.json) | [publication_label_benchmark.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py) |
| **EasyDesign numeric author-score replay on common rows**<br>`run3-diagnostics` | Run-3<br>AUTHOR_SCORE_REPLAY | [010](../tasks/010_crispr_diagnostics.md) | [diagnostic_review_limits.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/protocols/diagnostic_review_limits.json) · [diagnostic_numeric_inputs_only.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/data/diagnostic_numeric_inputs_only.csv) | [diagnostic_missingness.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/diagnostic_missingness.csv) · [validation.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/validation.json) | [report](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/REPORT.md)<br>[diagnostic_metrics.csv](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/reports/diagnostic_metrics.csv) | [publication_label_benchmark.py](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12/scripts/publication_label_benchmark.py) |
<!-- END run_comparison:traceability_history -->

### Per-task links

Each task's page lists its own run table; the registry also carries, for all 13 tasks, the
result record (Run-2), the Run-2 and Run-3 benchmark records, the active completed
benchmarks and where the latest evidence sits
([`task_records`](run_registry.json)).

## Evidence outside this repository

Some Run-4 records stay in the source workspace. They are listed here with their SHA-256,
so the content is identified even where the file itself is absent; a fresh clone does not
contain them.

<!-- BEGIN run_comparison:external_evidence -->
| File (source workspace) | What it records | SHA-256 |
| --- | --- | --- |
| `retry_scope.json` | Run-4 scope: scientific changes NONE; retry list; prohibitions | 05314757010d3ca048993f18f8307bdfe44079cee07e5ab556223fbe2ea831fd |
| `fresh_native_verification.json` | Run-4 fresh native inference verification for five models | 7cb94e0d9900bcd640a7bce1deeb4da579c8019dba5f3ffa64ac67c8e2b51a12 |
| `native_execution_records.json` | Run-4 commands, exit codes and timings | 92befcf7a93177c3ba0d9646415d861d671abbbfbe58381e5ef6082a681d6118 |
| `completed_only_publication.json` | Run-4 completed-only publication decision record | 41a79ca2c2ec1a9992486dc3e333b9db8ad6ee6e9403efc0ac43a8f649c52f48 |
| `additional_tool_setup_attempts.json` | Run-4 attempts to obtain remaining tool inputs (CRISPRi/a, CRISPRoff) | bd5c514ec7d1cf130c62702d2b0bced9baa8ef8f56a06357283bb4f54d7e273f |
| `CRISPRia_final_setup.json` | Run-4 CRISPRi/a environment created; benchmark not accepted | d85b978b1bcb6838cda5ca5d4ec8dc28f526daccdb83a18f932e4f753cc5621e |
<!-- END run_comparison:external_evidence -->

Two later campaigns exist in the source workspace and are **not published here**: a
configuration-comparison campaign on already-exposed datasets (2026-11-16) and a
replacement-model audit with one native CBE evaluation (2026-11-16). Neither changed a
production default, neither carries a run number in this repository, and neither is part of
the lineage above.

## Per-benchmark scope and limitations

Scope and limitation details per benchmark; each row's limitations are binding context for
any use of the number.

| ID | Model | Run | Report |
| --- | --- | --- | --- |
| 001 | RS3 Sequence held-out activity | Run-4_2026-11-12 | [Results](../results/benchmarks/001_RS3_Sequence/Run-4_2026-11-12/REPORT.md) |
| 002 | CRISPRon v1 external activity | Run-4_2026-11-12 | [Results](../results/benchmarks/002_CRISPRon/Run-4_2026-11-12/REPORT.md) |
| 003 | CFD2016 experimentally assayed specificity | Run-4_2026-11-12 | [Results](../results/benchmarks/003_CFD2016/Run-4_2026-11-12/REPORT.md) |
| 004 | BE-Hive BE4 any-edit efficiency | Run-4_2026-11-12 | [Results](../results/benchmarks/004_BEHive_BE4/Run-4_2026-11-12/REPORT.md) |
| 005 | PRIDICT2.0 published grouped OOF outcomes | Run-4_2026-11-12 | [Results](../results/benchmarks/005_PRIDICT2/Run-4_2026-11-12/REPORT.md) |
| 006 | DeepPrime base fixed test | Run-4_2026-11-12 | [Results](../results/benchmarks/006_DeepPrime_PE2/Run-4_2026-11-12/REPORT.md) |
| 007 | RFcombined published-method refit evaluation | Run-4_2026-11-12 | [Results](../results/benchmarks/007_RFcombined/Run-4_2026-11-12/REPORT.md) |

**001 — RS3 Sequence held-out activity.** Six author-defined activity cohorts; native
30-nt context and Hsu2013/Chen2013 tracr features; exact-20mer four-model
training-union exclusions; 23,629 unique contexts / 26,915 deduplicated dataset
observations. Limits: RS3 Sequence only, not Sequence+Target; gene-cluster intervals
for genome-wide cohorts, guide-row intervals otherwise; original source duplicate-row
weighting is a separate retained reproduction, not extra independent observations.
Fresh native inference retry completed.

**002 — CRISPRon v1 external activity.** Completed native v1 inference on the same six
RS3-publication common-exclusion cohorts; exact 30-nt contexts and native thermodynamic
inputs. Limits: this is the RS3 comparative held-out protocol, not a CRISPRon_v0
internal-0.80 reproduction or its different ≤3-mm training-exclusion procedure; no
cross-assay universal superiority claim. Prior completed native execution retained, not
rerun in this retry.

**003 — CFD2016 experimentally assayed specificity.** Native WT-SpCas9 CFD2016 scores
joined to 1,684 explicitly assayed cellular sites: 108 positive, 1,576 negative across
9 guides; corrected indel ≥ 0.1%; 3 annotated bulges excluded. Limits: negatives mean
below the assay threshold in this condition, not universal non-cleavage; nominal 0.1%
AmpliSeq sensitivity without individual-site read-depth LoD; recall@500 saturates due to
panel exhaustion. Fresh native inference retry completed.

**004 — BE-Hive BE4 any-edit efficiency.** Native released HEK293T/BE4 regressor on
9,975 measured external-library any-edit efficiency labels; known training 20-mer/31-nt
contexts excluded; source-used 31-nt feature encoding independently matched to native
input. Limits: BE4, not BE4max; target is normalized logit any-edit efficiency, not
intended-edit purity or genotype distribution; original internal tuning
membership/whole-gene exclusion not fully available; weak transfer. Fresh native
inference retry completed.

**005 — PRIDICT2.0 published grouped OOF outcomes.** Original Library-Diverse
group-fold assignments, matching cell heads and missing-label exclusions; two source
model families averaged within the single held-out fold only. Limits: complete
base-pretraining library overlap not audited; intended and unintended edit fractions
are separate endpoints and unintended-edit prediction is not purity validation; no
PE3-nick-design or all-edit-genotype conclusion. Fresh native inference retry completed.

*Naming note.* The matched published reference for this benchmark is the 2024 paper's
ρ = 0.91 (HEK293T) and 0.81 (K562) on Library-Diverse. A different headline, "ρ 0.85
intended / 0.78 purity" on a 92,423-pegRNA library, belongs to Mathis et al. 2023
(*Nat Biotechnol* 41:1151), which the 2024 paper calls "our previous PRIDICT1 model".
Documents in this repository label that earlier model inconsistently (PRIDICT2.0 in
[MODELS_AND_TOOLS.md](../MODELS_AND_TOOLS.md) and the research references; PRIDICT1 in
tasks 004 and 006). The naming should be reconciled in one place; it does not affect the
matched comparison.

**006 — DeepPrime base fixed test.** Original HEK293T/PE2/conventional-scaffold fixed
test n=28,883 against 259,910 training rows; zero exact-input and 74-nt-target
overlaps; native 74-nt/24-numeric inputs, source mean/std and 5-checkpoint ensemble.
Limits: only this matched editor/cell/scaffold condition evaluated; author-provided
upstream DeepSpCas9 feature retained, not substituted; no unintended-edit or purity
conclusion. Fresh native inference retry completed.

**007 — RFcombined published-method refit evaluation.** Completed 1,000 native
randomForest (2,000-tree/mtry-12) fits using the published 2,918-row 35-feature matrix,
source R-3.5 seed schedule, screen-balanced 70/30 splits and training-only scaling; all
1,000 partitions/predictions independently verified train/test-disjoint. Limits: a
completed qualified published-method reimplementation, not an exact replay of
conflicting source variants (comparative code uses defaults/finalCV mtry 10); published
precomputed features and global feature selection inherited. Prior completed native
execution retained, not rerun in this retry.

## Governance

Exact input/model manifests are inside each completed run; all copied scientific files
are bound by [PROVENANCE.json](../results/benchmarks/PROVENANCE.json) /
[PROVENANCE.sha256](../results/benchmarks/PROVENANCE.sha256). The Run-1 to Run-3 evidence
is bound by the archive's own inventory
([archive_inventory.json](../execution_history/before_completed_only_20261112T061830Z/archive_inventory.json),
269 files) and by the Run-2 campaign's
[PROVENANCE.json](../execution_history/before_completed_only_20261112T061830Z/benchmark/000_Protocol-reproduction/Run-2_2026-11-12/PROVENANCE.json)
(399 artifacts). Large datasets, weights and environments remain at indexed source
locations. Integrity is machine-checked by
[tests/test_completed_benchmarks.py](../tests/test_completed_benchmarks.py) (scope,
hashes, fresh-inference verification, metric recomputation, link resolution, archive
preservation) and [tests/test_run_traceability.py](../tests/test_run_traceability.py)
(registry links, comparison reproducibility). No wet-lab validation or calibrated
design-gate freeze is claimed.
