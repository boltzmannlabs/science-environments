# Agent Scientist Campaign Report - Synthetic Chemistry Tasks 007-011 (RUN-001, 2026-12-21)

- Executor: Hermes Agent Scientist (Boltzmann Labs), profile task-2, model qwen4-35b
- GitHub account: juturisaikiran1-ai (ID 262057423) | Branch: `agent-scientist/tasks-007-011-run-2026-12-21` | Base commit: 98eeafe959ad6e4698387830ccf11b75dd283313
- Scope: tasks 007, 008, 009, 010, 011 of `environments/synthetic_chemistry/tasks`
- Generated: 2026-12-21 11:35 UTC
- **No experimental data is generated or claimed.** Model-reported and literature-reported values are strictly separated in every artifact.

## 1. Campaign loop

For each task: multiple hypotheses generated -> ranked on a T/P/I matrix against `tasks/<id>/scoring.md`
-> most promising selected -> 7-step executable workflow designed -> executed with the Boltzmann
platform (`retrosynthesis`, `forward_reaction`, `condition_recommendation`, `impurity_prediction`;
SMILES-only payloads) + local RDKit 2026.09.3 + PubChem PUG REST as the public fallback ->
results evaluated against task objectives and literature anchors -> limitations recorded.
Frozen 2026-12-08 records (tasks 007-009) were reused, never overwritten; all new material lives
under per-task `RUN-001/` directories plus new `benchmarks/` directories and this report.

## 2. Headline metrics (model-reported; literature values never merged)

| Task | Hypotheses | Forward top-1 | Retro routes | Top route (model) | Condition top-1 | Impurity candidates | Verdict |
|---|---|---|---|---|---|---|---|
| 007 Pd/NHC Suzuki solvent screen | 6 | EXACT (frozen 29 preds / re-run 28) | 45 frozen / 53 re-run | Suzuki 78.01% / 75.73% | FAILED x2 (platform) | 21 | partial |
| 008 Bayesian flow Suzuki | 5 | EXACT (32 preds) | 25 exported (README cites 49) | Suzuki 77.35% (scores 0.8915) | 55.47% (batch-style) | 7 | partial |
| 009 SAC Buchwald-Hartwig | 7 | frozen MISMATCH (input-spec bug) -> corrected re-run EXACT (15 preds) | 49 | Ullmann-Goldberg C-N | FAILED (platform) | 16 | partial |
| 010 Adagrasib process | 5 | EXACT (29 preds, score 0.9999963) | 10 | amide disconnection, cost 143.11 | 47.94% (all 10 T3P) | 22 | partial |
| 011 Ceritinib DoE scale-up | 6 | EXACT (30 preds, C2 mono-adduct) | 37 | Goldberg SNAr, cost 19 | 30.99% (4/10 flagged invalid) | 5 | partial (DoE plan-only) |

Totals: **29 hypotheses** (6/5/7/5/6), **25 platform jobs** (12 frozen 2026-12-08 reused + 13
executed 2026-12-21; 3 failures, all `safe_to_retry=false`), **14 input structures validated** by
RDKit, **4 retrosynthesis scoring JSONs** persisted as primary route artifacts.

## 3. Per-task outcomes and selected hypotheses

- **007** - H1 forward reproduction (primary) + H2 Suzuki route recovery (co-primary) executed;
  H3 condition-failure reproducibility confirmed as an expected-failure control (Inkling fabrication
  2026-12-08, Inkling timeout 2026-12-21); H4 impurity profile confirmed (21 candidates, dimer +
  solvent-adduct classes); H5 solvent-polarity sensitivity deferred (condition tool down both runs);
  H6 oxidative-addition RDS mechanistic framing recorded at plan level (no DFT tool).
- **008** - H1 frozen-record authenticity + H2 Suzuki route at top-0 confirmed; H3 13-day record
  persistence confirmed (all doc_ids still pollable); H4 process-BO dimension disclosed as
  unexecutable (flow parameters have no tool encoder); H5 impurity plausibility confirmed.
  Paper-vs-model separation enforced: Molins et al. flow protocol quoted, never reconciled numerically.
- **009** - H1 falsified-and-documented: the frozen payload's declared "morpholine" SMILES
  `C1CCOCC1` is tetrahydropyran (oxane); the frozen top-1 (2-phenyloxane) is the CORRECT answer to
  the WRONG input. H6 corrected re-run (`Ic1ccccc1.C1COCCN1`, doc_id 6b290b20316258ab12f543d4):
  top-1 N-phenylmorpholine EXACT, score 1, feasibility 0.999. H2 Ullmann-Goldberg route recovery
  confirmed (top-0 of 49 routes); H3 condition failure documented; H5 impurity plausibility
  confirmed; H4/H7 SAC-catalyst and halide-trend dimensions disclosure-only.
- **010** - H1 amide/warhead disconnection confirmed (top-0 = C=C(F)C(=O)O route, cost 143.11,
  cheapest of 10 trees); H2 forward exact (adagrasib, 0.9999963); H3 T3P-class recommendation
  confirmed literature-aligned (all 10 candidates T3P; paper's 85% kept strictly separate from the
  model's 47.94% - qualitative alignment only); H4 warhead-relevant impurity classes flagged
  (nitrile hydrolysis, warhead dimer/oligomer, Michael-adduct, ammonium/Mg salts); H5 scale-up
  dimensions plan-only.
- **011** - H1 SNAr disconnection confirmed (Goldberg route top-1, cost 19); H2 forward exact
  (C2 mono-adduct); H3 regiochemistry finding documented (declared "2,4-dichloropyrimidine" SMILES
  is the 2,5-isomer; computations used declared SMILES); H4 mild-condition recommendation confirmed
  with flag (Cs2CO3/dioxane 20-30 C; 4/10 candidates invalid "no Pd" - model Suzuki-prior bias,
  since SNAr needs no Pd); H5 honesty anchor: no validated ceritinib DoE dataset exists;
  H6 `doe_plan.md` delivered plan-only (2^(6-2) screening 11 runs -> RSM 8-13 -> confirmation 2-3;
  blank response tables; Wall et al. methodology precedent only).

## 4. Cross-cutting findings

1. **Forward identity is the platform's strongest dimension**: exact top-1 recovery in 5/5 tasks
   (task 009 only after the input-spec bug was root-caused and one bounded corrected re-run).
2. **Retrosynthesis has a systematic ranking bias**: the task-supplied building-block pair never
   appeared in the top 5 in 007/008/009; the model prefers alternative leaving groups or
   protecting-group routes. Task 007 additionally showed a **polarity flip** between runs
   (aryl bromide + aryl boronic acid vs the reverse) - documented as model non-determinism.
3. **Condition-recommendation reliability is the weak dimension**: 3 of 6 attempts failed
   (007 x2, 009), all Inkling-backend (fabricated quantities / timeout) with the ChemDFM-v2
   fallback unavailable (no CUDA GPU; `safe_to_retry=false`); 010/011 succeeded the same day, so
   the failure is backend-specific, not payload-specific. Reproduced across two dates -> recorded
   as a platform limitation, not retried.
4. **Validation-first caught two input-specification bugs before execution**: task 009's
   name/SMILES mismatch (morpholine vs oxane) and task 011's isomer mislabel (2,4- vs
   2,5-dichloropyrimidine). Both were documented, not silently corrected; the 009 corrected re-run
   demonstrates the fix path.
5. **Model scores are uncalibrated**: retrosynthesis route scores (0.9999, 0.8915, 0.5545, 0.4455)
   live in nested `scores` fields with undocumented semantics; top-level `score` is 0/absent. All
   recorded verbatim; never compared across models or tasks as if calibrated.
6. **Paper-vs-model separation held everywhere**: 008 (flow protocol vs batch-style output),
   010 (47.94% vs 85%), 011 (worked example vs unvalidated case), 007 (1-butanol 76% literature
   row vs no model solvent ranking). No numerical superiority claims anywhere.

## 5. Tool-limitation roll-up (recorded in every gaps_and_limitations.md)

- No flow/reactor/process encoder: residence time, BPR, coil geometry, biphasic ratios, BO
  acquisition parameters unencodable (008, 010 scale-up, 011 DoE -> plan-only).
- No DFT/TS tools: mechanistic hypotheses (007 H6) plan-level only.
- No heterogeneous-catalyst encoder: 009's Pd1@C3N4 disclosure-only.
- forward/condition/impurity jobs expose no downloadable artifact (only retrosynthesis does):
  sanitized top-level fields + doc_id re-poll recipes recorded instead.
- Private object storage: fresh signed URLs only (300 s expiry); no signatures committed.

## 6. Reproducibility

- Every platform result carries its `doc_id` + `job_name`; re-poll with
  `boltzmann_status(doc_id=..., job_name=...)`. Full ledgers: per-task
  `RUN-001/artifacts/execution_results.json` and `RUN-001/run_log.md`.
- Structure validation is re-runnable:
  `python environments/synthetic_chemistry/scripts/agent_scientist_validate.py`.
- Environment, tool versions, policies and no-overwrite statement:
  `environments/synthetic_chemistry/config/agent_scientist_run_2026-12-21.json` and per-task
  `RUN-001/artifacts/provenance.json`.
- No-overwrite: frozen 2026-12-08 records untouched; everything new is under `RUN-001/`,
  new `benchmarks/` dirs, this report, and the config file, on the campaign branch.

## 7. Artifact map

| Location | Contents |
|---|---|
| `results/task-007..011/RUN-001/` | hypotheses.md, workflow_plan.md, run_log.md, gaps_and_limitations.md, summary.md, REPORT.md, evaluation.json, comparison_report.md, doe_plan.md (011) |
| `results/task-007..011/RUN-001/artifacts/` | execution_results.json, task_record.json, provenance.json, structure_validation.json, 4x retrosynthesis scoring JSON, README.md |
| `results/task-007..011/` | README.md (links), task_record.json |
| `benchmarks/task-007..011/` | README.md, papers.md, achieved_metrics.json (schema v1) |
| `config/agent_scientist_run_2026-12-21.json` | run configuration, tool policies, scope |
| `scripts/agent_scientist_validate.py` | RDKit structure validation (14 structures) |
| This file | consolidated comparison of all 5 tasks |

## 8. Verdict

All five tasks reached **partial** completion: every executable chemistry dimension was exercised
and recorded (forward identity exact in 5/5 after one documented input correction), while the
process/BO/DoE/mechanistic dimensions are plan-only because no execution tools exist, and the
condition dimension is partially blocked by a reproduced platform failure. Nothing was fabricated
to close a gap; every missing number is null or marked as a limitation.

Generated 2026-12-21 11:35 UTC. No experimental data is generated or claimed.
