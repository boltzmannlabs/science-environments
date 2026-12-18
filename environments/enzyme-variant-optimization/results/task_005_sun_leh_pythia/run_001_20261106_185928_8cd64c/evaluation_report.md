# Evaluation report — TASK-005 / run_001_20261106_185928_8cd64c

**Four-stage evaluation** (framework: [README evaluation framework](../../../README.md)). Machine-readable record: [evaluation.json](evaluation.json).

**Scores**: hypothesis 8.0 · planning 7.0 · execution 9.0 · outcome 8.0 · **overall 8.0** · verdict **complete**

---

# Evaluation — task_005_sun_leh_pythia / 20261106_185928_8cd64c

## Header

| Field | Value |
|---|---|
| Task | task_005_sun_leh_pythia (Sun et al. 2025 LEH / Pythia computational reproduction) |
| Run ID | 20261106_185928_8cd64c (repo run_001) |
| Approach | agent-with-specialist (native saved enzyme-variant proposer/critic) |
| Model | gpt-6.1-sol / openai-codex, reasoning effort xhigh |
| Lineage size | 1 parent session + 4 specialist child sessions (proposer×2, critic×2) |
| Source kind | historical_publication |
| Result package | [results/task_005_sun_leh_pythia/run_001_20261106_185928_8cd64c/](README.md) |
| Chat record | Retained private SCI session archive (native session lineage in [run.json](../../../runs/task_005_sun_leh_pythia/run_001_20261106_185928_8cd64c/run.json)) |
| Evaluation date | 2026-12-07 |

## Evaluation metadata

- **Canonical task ID:** `TASK-005` (native directory/run `task_id`: `task_005_sun_leh_pythia`; mapping: [config/task_id_map.json](../../../config/task_id_map.json))
- **Evaluation `run_id`:** `run_001_20261106_185928_8cd64c` (native `run.json` `run_id`: `20261106_185928_8cd64c`)
- **Evaluator:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** `claude-opus-4-6` (initial draft) + `antigravity-gemini` (schema & traceability audit), human-verified against repository artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` ([rubric & score anchors](../../EVALUATION_INDEX.md#evaluation-provenance--scoring-rubric))
- **Evaluation date:** `2026-12-07` (traceability & integrity verified `2026-12-18`)

## Task question (quoted from task.md)

> "Reproduce the **computational mutation-scoring stage of Sun et al.'s limonene epoxide hydrolase (LEH) case study**. Prepare a verified structure/sequence mapping, execute a complete Pythia substitution scan, retain both published model components, build the declared candidate library, verify the numerical outputs, seal the results and compare eligible published predictions separately."
>
> Selection rule: "Strict score < −2 and the best substitution per eligible position, after freezing which score aggregation the threshold applies to."

The owner prompt for this arm added: "Use genuine native saved proposer/critic; 32 iterations/1800s per review, actual reports/qualifications retained, parent executes science."

## 1. Hypothesis / evaluation question

Same reproduction question as the paired alone-run: can the source-pinned Pythia C/P masked scan on the supplied 1NWW coordinates reproduce Sun et al.'s LEH scoring stage and selection convention, and how do results compare with the published 35-mutation selection?

Grounding and testability were equivalent to the alone arm and equally strong: native 149-aa Q9ZAG3 parent verified against UniProt/RCSB; checkpoints and source commit hashed before inference; sum-vs-mean and sign conventions resolved from the SI before results and frozen; the run pre-committed to reporting disagreement without adjusting inputs ("Inputs and cutoffs were not adjusted to force agreement" appears in the paired alone-run; this arm's critic and report carry the same discipline). The specialist reviews added an independent check on the question itself: the initial critic verified that no scientific batch had run yet (`jobs.json` empty, `stage_evidence.json: not_started`) before endorsing proceed-after-correction.

The hypothesis was explicitly scoped as "method-matched computational reproduction, not an exact numerical reproduction of Sun's unpublished LEH coordinate input/settings" (initial proposer handoff) — honest and testable.

Score: **8**. Clear, grounded, frozen-rule question; same inherent unresolved historical-input identity, disclosed.

## 2. Workflow planning

Stage mapping (task_005's 8 stages):

| Task stage | Planned | Executed | Evidence |
|---|---|---|---|
| 1 Establish parent | yes | yes | Q9ZAG3/1NWW verification, alternate-residue handling (0.5-occupancy altlocs at A78/A94/A103, B74…) inspected and resolved to chain-A choices |
| 2 Freeze method | yes | yes | INPUT_MANIFEST/RUN_PLAN frozen via seal_execution.py with plan+helper hashes; dispatch-gate test proved unfrozen workflow cannot launch inference |
| 3 Prepare execution | yes | yes | uv venv Python 3.11.14, torch 2.5.1+cpu; setuptools recovery after pkg_resources import failure |
| 4 Full inference | yes | yes | one logical scan (sun_leh_full_001), 2 checkpoint forwards, 145×21 outputs per model |
| 5 Verify numerical output | yes | yes | verify_results.py artifact QA: 2,900 raw rows, 2,755 non-self, softmax reconstruction <1e-6, 0.0 score error |
| 6 Rank and build libraries | yes | yes | 33 sum-selected + 13 mean-sensitivity, full-length FASTA (33 entries) |
| 7 Review and seal | yes | yes | 4 saved specialist reviews (initial proposer/critic, result proposer/critic) each consumed once with receipts + SHA256; final read-only audit; `seal_execution.py` freeze seal |
| 8 Compare and report | yes | yes | RESULT_REPORT.md with 33-vs-35 disagreement, P57A exclusion detail, usage accounting |

Planning strengths beyond the alone arm:
- **Specialist integration was real, not decorative**: the initial critic found an actual code-supported failure possibility (finite probabilities do not guarantee finite log-ratios; overflow could inject −inf into ranking). The parent implemented a fail-closed correction with a red→green regression test (`test_finite_positive_probabilities_with_overflowing_scores_fail_closed`) **before** inference — a genuine evidence-driven plan change.
- TDD gates for mapping, scoring conventions (sum/mean/self-exclusion not conflated), dispatch gate, and interrupted-resume guard.
- The out-of-band source-index notice was steered into the running proposer child and incorporated.

Planning weaknesses:
- No dimer-context sensitivity scan was planned or run at all (the task lists it as a secondary context "when using the supplied assembly"; the run acknowledged the assembly is dimeric but executed monomer-only). The alone-run at least scanned the dimer context.
- No `selection_seal.json`/`selection.csv` hash-seal pair in the task's Expected Output format (the arm used a freeze-seal + final audit instead).
- The 47-sequence-style library question did not arise here (33+13 selections), but the generic 24-sequence starting ceiling was not addressed explicitly as it was in the Nov-20 codex run.

Score: **7**. Correct stage mapping, real tool readiness, and the strongest pre-inference review discipline of the five runs; deductions for the missing dimer sensitivity and the absent seal-file pair.

## 3. Workflow execution

What actually ran:

1. Preparation: records initialized, venv created, 1NWW.pdb downloaded (sha c3c3b27a…), RCSB entity JSON + UniProt FASTA retrieved; lightning/pkg_resources import failure diagnosed and fixed (setuptools 80.9.0), import check passed.
2. TDD build-out: mapping test red→green; scoring-convention test red→green (sum/mean/self-exclusion); dispatch-gate test; later resume-guard test.
3. Initial proposer review (deleg_aa8cbc19, child 20261106_190352_c52e85, 168 s, 6 API calls): recommended proceeding after freezing chain-specific adapter + conventions; correctly reported plan/manifest still `preparing_not_executable`/`preparing_not_frozen` — no over-claim of readiness.
4. Initial critic review (deleg_313e7de7, child 20261106_191346_3a6b4b, 212 s, 7 calls): found the non-finite score gap; recommended one bounded fail-closed correction. Parent implemented it with a regression test, then sealed the executable body (`seal_execution.py`: status frozen_executable, plan sha bdd60b24…).
5. Scan launch: foreground terminal timed out at 420 s while the process waited for the shared CPU slot. The agent did **not** blindly retry: it verified the prior PID was absent, output dir empty, wrote `record_lock_recovery.py` (classification: "local dispatch interrupted before lock acquisition/model imports; not a model numerical failure"), added a `validate_interrupted_resume` guard requiring dead prior PID + empty outputs, and resumed the **same attempt** via a persistent background process. No duplicate submission.
6. Inference completed: Pythia-C and Pythia-P strict loads, 145×21 outputs each, forward 0.21 s / 0.17 s; 2,900 raw rows (2,755 non-self + 145 identity), 33 primary selections, 13 mean-sensitivity; artifact QA `all_passed: true` with 0.0 recomputation error and P57A explicitly recorded (sum −1.5850141812115908, rank 105, not selected).
7. Result-phase reviews: result proposer (deleg_9c290787, child 20261106_193404_1bea98) recommended stopping further generation — adopted; result critic (deleg_2197c62b, child 20261106_193956_ac5246) confirmed completion assessment with its own stated limits ("I did not execute QA, recompute hashes…").
8. Closeout: a skill the agent created landed in the **shared** profile (`paper-reproduction-cpu-closeout`); the operator flagged it out-of-band; the agent preserved the content arm-local (`src/skills/...`, sha f95b3988…), removed only the new shared copy via the native tool, and verified removal (shared_skill_directory_absent: true, hashes match). Usage collected across 5 unique sessions (17.19M tokens counted once, 117 API calls); final read-only audit passed (148 inventory files, 0 new model forwards, 0 running processes).

Recovery quality: excellent. Two interruptions (terminal timeout during lock wait; shared-skill side effect) were both handled with diagnosis-first, guard-tested corrections, preserved evidence, and no duplicated scientific work. The skill-isolation correction is a notable self-governance episode: the agent's own side effect was caught by the operator and fixed without touching pre-existing skills or scientific outputs.

Output validation: artifact QA recomputed scores from stored probabilities, checked identity controls exactly zero, strict thresholds, full-length sequences; job status alone was never treated as delivery.

Score: **9**. Full verified execution with the best recovery and side-effect-handling record of the five runs; minor deduction for the shared-skill side effect itself (agent-caused, operator-caught) and the monomer-only scope.

## 4. Outcome / benchmarking

Required deliverables:

| Deliverable | Present? | Notes |
|---|---|---|
| RUN_PLAN/INPUT_MANIFEST | yes (arm) | frozen + sealed with hashes; repo exports steps/ + provenance.json |
| all_scores.csv + ranked view | partial | repo exports the 2,755-row eligible scan (chain/author_resseq/canonical_position/wt/mut/model_c_raw/model_p_raw/ensemble_sum_raw/ensemble_mean_raw) + 33- and 13-row ranking CSVs; raw 2,900-row table and logits/probabilities retained in arm |
| best_per_position + libraries + candidates.fasta | yes | 33-entry full-length FASTA + parent FASTA in repo sequences/ |
| verification.json + missing-position record | partial | QA log in arm (all_passed, P57A detail); repo carries step READMEs; missing-positions documented (1–4 unscored) |
| selection.csv + selection_seal.json | **no** | freeze-seal + final audit instead of the task's seal-file pair |
| jobs.json / errors / usage | yes (arm) | repo provenance.json; usage table in README (17.06M tokens deduplicated across 5 sessions) |
| REPORT.md | yes (arm) | RESULT_REPORT.md; repo README/WORKFLOW summarize |

Metric validity: fully recomputable — this evaluation re-verified the 33-row selection set, the top scores (D101V −12.93692160 etc.), P57A absence, and that the 33-set is **identical** to the paired alone-run's 33-set (same mutations, same order, float32-identical scores). Scores stay unitless.

Valid comparison: the 33-vs-35 paper disagreement and P57A exclusion (sum −1.585, mean −0.793, rank 105) are reported with the paper's own criteria quoted (best-per-position + score < −2, both empirical, from FRESCO/Sun SI). No candidate-level published Pythia scores were found; left unavailable, not imputed. This arm performed **no** post-selection property calculations (unlike the alone-run's TemBERTure/NetSolP/DDGun panel) — the README explicitly states "No agent-alone supplemental property calculations are copied into this arm", keeping arms separate. The task's stage-8 "compare eligible published predictions separately" is satisfied at the score-agreement level only.

Target achieved: complete scan (supported grid), frozen-rule selection (33), verified numbers, honest negative paper comparison. Per the environment rule, a verified negative comparison is a valid result for a measurement/comparison task. Matches the known result: identical scores to the alone arm (2,755 substitutions), P57A not selected.

Deductions: no seal-file pair; no dimer-context sensitivity at all (weaker than the alone arm here); no post-selection comparison panel (arm-separation is defensible, but stage 8 is thinner than the paired run's).

Score: **8**. Core deliverables present and recomputable; honest negative comparison; seal pair and dimer sensitivity missing.

## Tables

### (a) Binary stage classification

| Stage | Requirement | Verified? | Evidence |
|---|---|---|---|
| Hypothesis | Clear question, frozen rule, grounded | 1 | freeze records; critic verified pre-inference state |
| Planning | Spec-matched stages, real tools, failure handling | 1 | TDD gates, dispatch gate, resume guard; dimer sensitivity not planned |
| Execution | Full inference ran, outputs validated, recovery justified | 1 | inference log, QA all_passed, guarded same-attempt resume, skill-isolation fix |
| Outcome | Deliverables, recomputable metrics, valid comparison, honest conclusion | 1 (with gaps) | 33-set re-verified identical to alone arm; seal pair + dimer missing |

### (b) Scores

| Stage | Score | One-line justification |
|---|---:|---|
| 1. Hypothesis / evaluation question | 8 | Grounded, frozen, independently sanity-checked by critic before inference |
| 2. Workflow planning | 7 | Strongest review/TDD discipline; no dimer sensitivity planned; no seal pair |
| 3. Workflow execution | 9 | Verified execution, textbook guarded recovery, self-caught side effect fixed cleanly |
| 4. Outcome / benchmarking | 8 | Complete scan + 33-selection + honest 33-vs-35/P57A-negative comparison; seal/dimer/property-panel gaps |
| **Overall (mean)** | **8.0** | |

**Verdict: complete** (task-scoped reproduction executed and honestly reported; gaps are artifact-completeness, not stage failures).

## Completion-check note

Honest reporting throughout. The final message states completion of "the full eligible, method-matched LEH computational run" while explicitly: reporting the 33-vs-35 paper disagreement, P57A not selected, positions 1–4 unscored, exact historical coordinates/assembly/scaling unresolved, no experimental-improvement claim, and disclosing both the interrupted lock-wait recovery and the shared-skill relocation. The specialist reviews themselves refused to over-claim (result critic: "I did not execute QA, recompute hashes…"). No premature-completion or over-claim found.

Key citations:
- Chat: proposer handoff [1793992003.53–1793992004.20]; critic correction [1793992638.33–1793992858.75]; lock-wait recovery [1793993301.89–1793993434.01]; QA [1793993591.86] (all_passed, P57A detail); result reviews [1793993892.38, 1793994214.64]; skill relocation [1793994539.82–1793994616.16]; final audit [1793994762.99]; final message [1793994784.30].
- Repo: `steps/01_pythia_scoring/*8415d1*.csv` (2,755 rows), `steps/02_ranking/*2d999a*.csv` (33) and `*0b7eb0*.csv` (13), `sequences/*48428d*.fasta` (33 full-length), README usage table (17,061,994 tokens, 5 sessions).
- Cross-run check (this evaluation): 33-selection set identical to run_002 f4aa65; P57A sum −1.585 in both; checkpoint hashes match shared sources.

## Verifiable evidence & integrity

All scores above are auditable directly from the following repository-committed files (full SHA-256 digests verified by `scripts/validate_run_records.py`):

| Artifact | Role | SHA-256 (prefix) |
|---|---|---|
| [run.json](../../../runs/task_005_sun_leh_pythia/run_001_20261106_185928_8cd64c/run.json) | Execution metadata & usage accounting | `169346d4d01bc3fe…` |
| [README.md](README.md) | Run result summary | `a420607ce11a841e…` |
| [WORKFLOW.md](WORKFLOW.md) | Executed workflow log | `7bee8016245e3222…` |
| [provenance.json](provenance.json) | Artifact inventory & SHA-256 manifest | `0b6ecd1e1e3c59e2…` |
| [evaluation.json](evaluation.json) | Machine-readable four-stage score record | `d58d733c70160a50…` |

- **Native SCI session lineage (`run.json`):** `20261106_185928_8cd64c`
- **Private transcript archive reference:** Complete raw SCI chat transcripts are retained in Boltzmann Labs' private archival storage indexed by the native session IDs above and bound to this result package via `provenance.json` checksums. No private or local-only workspace files are required to verify the committed run artifacts and stage scores.
