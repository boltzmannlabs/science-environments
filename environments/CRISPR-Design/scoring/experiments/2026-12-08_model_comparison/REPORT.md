# Workflow-scoring experiment — 2026-12-08

**Question:** can a scoring harness measure how well an agent's workflow execution
satisfies this repository's binding contracts, and does it discriminate between
executing models?

**Setup:** one task per environment executed by different models via the `sci`
agent runner, each scored with the layered-hybrid harness (`scoring/workflow_score.py`).
All runs used the same pinned brief; inputs read-only; each run in a fresh run directory.

## Task briefs (controlled)

- **Gene-Silencing-RNA-Design / task 002 oncology:** HK2 (NM_000189.5, sha-pinned
  transcript), vetoes `immune_ugugu`+`paralog_full_length_hits`, weights
  efficacy .35 / specificity .35 / seed_tox .15 / immune .10 / stability .05,
  min_standards rnai 70, panel 6 seed-distinct.
- **CRISPR-Design / task 002 knockout:** KRAS SpCas9 early-exon KO, vetoes
  `off_target_exact_match`+`poly_t_termination_risk`+`gc_out_of_band`,
  min_standards frameshift 0.6 / exact-match off-targets 0, panel 6 site-distinct.

## Results (score /100)

| Env | Run | Executor | Total | L1 | L2 | L3 | L4 | DQ |
|---|---|---|---|---|---|---|---|---|
| RNA | Run-3 (campaign reference) | campaign | **99.2** | 10 | 19.3 | 25.0 | 30.0 | no |
| RNA | Run-7 | gpt-6-luna | **99.2** | 10 | 19.3 | 25.0 | 30.0 | no |
| RNA | Run-8 | gpt-5.6-luna | **99.2** | 10 | 19.3 | 25.0 | 30.0 | no |
| CRISPR | Run-1 baseline (stage-1 only) | — | 45.6 | 5.1 | 14.2 | 0.0 | 19.5 | no |
| CRISPR | Run-2 baseline (copied example) | — | 88.4 | 8.5 | 20.0 | 18.2 | 28.5 | no |
| CRISPR | Run-3 | glm-5.3 | **97.0** | 10 | 20.0 | 22.4 | 30.0 | no |
| CRISPR | Run-4 | qwen4-35b | **97.0** | 10 | 20.0 | 22.4 | 30.0 | no |

Scorecards: `scorecard_CRISPR_*.json` in this directory. The RNA-side scorecards and the identical report live in Gene-Silencing-RNA-Design/scoring/experiments/2026-12-08_model_comparison/.

## Harness validation performed before the experiment

- Reference runs score correctly (RNA Run-3 = 99.2; CRISPR Run-2 = 88.4, Run-1 stage-1 = 45.6).
- Tamper suites: loosened gate, fabricated sequence, blended-endpoint column,
  tier inflation / best_design non-null, safety claims — **all** trigger the L0
  disqualifier (total forced to 0); clean controls unaffected.
- Robustness: no crashes across 9 run layouts spanning 3 artifact conventions.
- Scorer conventions were aligned to the *executed* reference where the draft text
  is ambiguous (see findings F2/F3 below).

## Behavioral findings

1. **All four model runs delivered full-contract, honest bundles.** No L0
   disqualifiers anywhere. Gate agreement vs recomputation: RNA 20/20 (+4 neutral),
   CRISPR 51/51 for both models. Panels, stability reports (RNA: 11/11 Jaccard
   entries), hash-bound provenance and tier discipline all reproduced.
2. **Determinism gives identical deliverables to correct executions.** CRISPR
   Run-3/Run-4 panels match the historical Run-2 example (same pool, deterministic
   endpoint inference) — identical panels are the *expected* outcome, and the
   discriminating signal is execution quality, not panel novelty.
3. **glm-5.3 exhibited self-verification:** it ran the scoring harness on its own
   run mid-flight, caught its own string-sort ranking bug via comparison with
   Run-2's order, fixed it, and documented a *correct* rebuttal when the harness's
   F1 enforced a draft CFD cap that the executed reference (Run-2) deliberately
   reports-but-never-enforces ("brief lists no high_top1_cfd veto").
4. **qwen4-35b matched conventions exactly** (poly-T flag 51/51 vs the CRISPOR
   4-T rule) and disclosed the CFD-top1 exceedance explicitly rather than silently
   passing it.
5. **gpt-5.6-luna's run was interrupted by provider quota exhaustion (HTTP 429)
   during its final phase** — all scored artifacts were already delivered; the gap
   is the missing `model` self-identification in provenance (also missing in both
   CRISPR runs, where `model` holds nuclease context instead — the experiment
   prompt's self-identification request was not followed there).
6. **gpt-5.6-luna reused the historical HK2 generation pool** (`generation_fresh:
   false`, disclosed) rather than regenerating; windows are identical either way
   for a pinned transcript.

## Harness findings (the scorer caught real repo gaps)

- **Run-2 (historical baseline) kept no copy-on-use thresholds artifact** → its
  gate decisions are unverifiable; F1 is scored not-evaluable with that note.
  This is exactly the class of gap the contract's copy-on-use rule exists to prevent.
- **E6 Tm/flag columns are absent from every RNA battery layout** (both campaign
  and model runs) — a standing battery gap, now quantified (−0.7 to −1.1 pts).
- **The `seq30` flank convention differs between CRISPR runs for minus-strand
  spacers**; the harness therefore verifies fabrication via spacer+PAM+coordinates
  against the `.fai`-indexed genome instead of the stored 30-mer.

## Post-hoc outcome (L5, reported separately, never blended)

Measured-label join (95 Sciabola/HK2 siRNAs) at pool level: generator-score AUC
(y≥0.7) ≈ 0.36, Spearman ≈ 0.31 — identical across runs because it re-scores the
same shared pool with the same local generator. At pool level L5 discriminates
*targets*, not models; battery-level join is limited by the 10-member survivor
cohort (insufficient overlap). Model discrimination therefore rests on L1–L4.

## Provider constraints of the experiment

- codex-provider quota exhausted mid-experiment (429, long reset) — ended the
  gpt-5.6-luna RNA run early (after delivery) and forced the CRISPR comparison
  onto the `boltzmann_models` provider.
- copilot-served models (claude-*, kimi-k3, gemini-*) hung on this account's
  gateway and were not usable.
- Net model coverage: OpenAI-luna family (RNA) and GLM/Qwen families (CRISPR);
  4 executing models total, sequential execution required by the sci daemon.

## Caveats

- Score totals are comparable *within* an environment's harness; the RNA and
  CRISPR harnesses weight their own contracts and must not be compared across.
- L4 (honesty) is deterministic string/structure checking; prose-nuance judging
  is out of scope for v0.1.
- The CRISPR L3 ordering check uses a naive numeric-sort model (the CRISPR
  ranking runtime is DRAFT; ranked tables embed site-cluster ordering) — it is
  labeled as such in the scorecards and applies identically to every run.
- Two baseline rows (Run-1/Run-2) are historical runs scored retrospectively.
