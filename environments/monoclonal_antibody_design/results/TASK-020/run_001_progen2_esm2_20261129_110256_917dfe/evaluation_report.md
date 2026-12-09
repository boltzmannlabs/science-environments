# Evaluation report — TASK-020 / run_001_progen2_esm2_20261129_110256_917dfe

- **Task ID:** `TASK-020` (`task_020_flab_antibody_developability_ranking`)
- **Run ID:** `run_001_progen2_esm2_20261129_110256_917dfe`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.5 | published Pearson/Spearman/Kendall targets; second arm explicitly non-reproduction |
| `workflow_planning` | 1 | Correct | 9.5 | method_freeze.json, sign rule, labels separated; preflight defect caught |
| `workflow_execution` | 1 | Successful | 8.5 | adapter repaired, zero-failure shards; blocking CI finding fixed iteratively |
| `outcome` | 1 | Accepted | 9.0 | all six correlations reported; shortfall attributed and independently reviewed |

## Run context

**Record 1**  Completed specialist developability ranking · specialist.
**Verified session**  `task20_subagent` · `20261129_110256_917dfe`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.5/10`)

**Score justification:** published Pearson/Spearman/Kendall targets; second arm explicitly non-reproduction

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-020-flab-antibody-developability-ranking/task.md), [benchmark definition](../../../benchmark/definitions/TASK-020/reference.md), [workflow record](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Could a reproduction of the FLAb ProGen2-Small perplexity scorer recover the published Koenig G6.31 expression-enrichment correlations on all 4,275 paired variants?

The specialist asked whether the FLAb-pinned autoregressive token perplexity for ProGen2-Small, with heavy and light chains scored separately and averaged, would rank the Koenig 2017 G6.31 single-point variants by expression enrichment at the published level of Pearson 0.56160, Spearman 0.44928 and Kendall 0.30745. A second arm, ESM-2 150M masked pseudo-perplexity, was included as an independent ranking on the same population; no published Koenig G6 row exists for that model, so it was never framed as a reproduction. The endpoint was expression enrichment only, with binding, thermostability, immunogenicity and yield out of scope.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** method_freeze.json, sign rule, labels separated; preflight defect caught

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe.json), [workflow record](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/workflow.md), [input manifest](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/input_manifest.json), [run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Separated an unlabeled scoring panel from evaluator-only labels, froze the method, sign rule and top-20 rule, and pre-declared two scoring arms with a frozen-rank join before any metric.

The hierarchy (`antibody-specialist-v2` root `sa-0-ad8f0062` → coordinator `sa-0-4d3bf3c8`) returned five leaf records: antigen `sa-0-f09f1244`, tool scout `sa-1-209d1626`, workflow scientist `sa-0-d39c963d`, benchmark analyst `sa-2-56f6058a` and preflight reviewer `sa-0-946b0f0f`; all 50 findings were dispositioned in the ledger. The plan pinned FLAb commit `e05e3f01…` (`koenig2017mutational_er_g6.csv`, sha256 `7ec320e6…`, 1,093,769 bytes) and verified 4,275 complete unique pairs rather than the 4,276 in the source metadata. Scoring inputs carried only heavy/light/pair ID (`panel_unlabeled.csv`, sha256 `9fc30db0…`); enrichment labels were restricted to `labels_restricted.csv`. `method_freeze.json` fixed G1 ProGen2-Small (per-chain perplexity averaged, no GS linker, tokens 5..29 with one-token shift, seed 42, fp16) and G2 ESM-2 150M (`esm2_150M_score`, separate chains averaged, fp32, seed 42), with lower perplexity as favorable and the favorable-positive values reported as the explicit negative of the raw signed statistic. The preflight reviewer flagged a blocking defect before any scoring: the pinned upstream adapter `flab_pin_progen2_score.py` did not compile because seven checkpoint lines lacked closing parentheses, and it computed only Spearman despite its docstring.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** adapter repaired, zero-failure shards; blocking CI finding fixed iteratively

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/execution_summary.md), [run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Repaired the pinned adapter, scored 4,275 pairs with two models in nine shards each with zero failures, froze both rankings at 13:51:22Z, and joined labels only afterwards.

The first two pilot rows failed with `AttributeError: 'ProGenModel' object has no attribute 'get_head_mask'` under the TensorFlow 5.3-incompatible environment; the failed CSVs are retained under `raw/failed_attempts/`. MAIN repaired the seven missing parentheses, adapted the runtime tokenizer, and ran both arms as nine deterministic shards (eight of 500 rows, final shard 275) under shared RAM→GPU locks with a 2 GiB reserve. G1 ProGen2-Small (weights `hugohrban/progen2-small`) and G2 ESM-2 150M each returned 4,275 finite scores with `failed_count` 0. `ranking_freeze_manifest.json` froze both top-20 tables at 2026-11-29T13:51:22Z with shard hashes and recorded `label_file_read: false`; four IDs overlap between the two top-20 lists. `evaluate.py` then produced the first version of the metrics, and the independent reviewer (`monoclonal-evidence-reviewer-v2`, `sa-0-bc7b9c9c`) raised a blocking finding on the missing bootstrap confidence intervals. Two further evaluation and package iterations (`EVAL_LABELS_v2/v3`, `PACKAGE_G2_v2/v3`) followed, and the final review reproduced all six signed correlations and closed with `accept_with_notes`, leaving three non-blocking documentation notes: stale CI prose in the `run.json` stage summary, a superseded `build_comparison.py` generator, and a swapped native-ID pair in the benchmark-analyst leaf.

## 4. Outcome — Accepted (`classification: 1`, `regression: 9.0/10`)

**Score justification:** all six correlations reported; shortfall attributed and independently reviewed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-020/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

ProGen2-Small fell short of the published row on all three coefficients (0.31804 / 0.38634 / 0.26376 versus 0.56160 / 0.44928 / 0.30745); ESM-2 150M reached 0.46469 / 0.44202 / 0.30031 with no published comparator.

In favorable-positive orientation the G1 ProGen2-Small reproduction gave Pearson 0.31804 (p = 4.4e-101), Spearman 0.38634 (p = 3.3e-152) and Kendall tau-b 0.26376 (p = 2.0e-147) on 4,275 matched rows, a Pearson shortfall of 0.244 against the FLAb supplement row; the raw signed values were −0.31804, −0.38634 and −0.26376 because lower perplexity tracks higher enrichment. The report attributes the residual deviation to checkpoint provenance (a public Hugging Face reproduction of ProGen2-Small) and runtime-version adaptation rather than to the scoring equation, which was matched to the pinned source before comparison. G2 ESM-2 150M gave Pearson 0.46469 (p = 5.0e-228), Spearman 0.44202 (p = 5.4e-204) and tau-b 0.30031 (p = 1.7e-190) and is recorded under `newly_calculated_no_published_reference`. No variant was redesigned or excluded, and the source CSV contains no explicit WT row, so no control-versus-mutant improvement is claimed. `matched_reference_finding.json` carries `matched_reference_numeric_gain: false` and `confirmed_paper_equivalent_benchmark_win: false`; `base_vs_specialist.json` lists `base_runs: []` with status `no_packaged_base_agent_run` and `controlled_harness_superiority_established: false`. The package holds `candidates.csv` with both scores and ranks for 4,275 pairs, a 40-row `shortlist.csv`, an 8,550-record FASTA and 12 metric rows.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-020-flab-antibody-developability-ranking/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-020/reference.md)
- [Run configuration](../../../config/tasks/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe.json)
- [Workflow record](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/workflow.md)
- [Input manifest](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/logs/execution_summary.md)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_comparison.py)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_ledger_plan.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/build_ledger_plan.py)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/close_review_finding.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/close_review_finding.py)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/decide_findings.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/decide_findings.py)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/evaluate.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/evaluate.py)
- [Run code (`original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/freeze_ranks.py`)](../../../runs/TASK-020/run_001_progen2_esm2_20261129_110256_917dfe/code/original/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129t105945z/code/freeze_ranks.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-020/comparisons/specialist_vs_reference.md)
